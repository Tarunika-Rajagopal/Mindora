"""Owner-specific evidence graphs. Stored snapshots are never trusted for reads."""

import re
import unicodedata
from datetime import UTC, datetime
from uuid import UUID

import networkx as nx
from fastapi import APIRouter
from fastapi.encoders import jsonable_encoder
from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert

from backend.contracts import Rejection
from backend.insights.core import digest
from backend.learning import NEEDS, PAIR, project
from backend.memory import project as memory
from backend.models import annotations as notes
from backend.models import knowledge_maps as maps
from backend.quiz import Scope, facts, history
from backend.reading.api import library, lock
from backend.routes import DB, Principal
from backend.tutor import story

router = APIRouter(prefix="/api/v1/reading/{book}")
ALIASES = {
    "h2o": "water",
    "தண்ணீர்": "water",
    "நீர்": "water",
    "aqua": "water",
    "automobile": "car",
}


def norm(s):
    return unicodedata.normalize("NFKC", s).strip().casefold()


def match(a, b):
    x, y = norm(a["term"]), norm(b["term"])
    if a["kind"] != b["kind"] or a["book"] == b["book"]:
        return
    if x == y:
        if (
            a["definition"]
            and b["definition"]
            and norm(a["definition"]) != norm(b["definition"])
        ):
            return "compare definitions"
        return "shared term"
    if ALIASES.get(x, x) == ALIASES.get(y, y):
        return "possible synonym"


def link(g, s, t, verb, evidence, fiction=False):
    if s == t or s not in g or t not in g or g.has_edge(s, t, key=verb):
        return False
    a, b = g.nodes[s], g.nodes[t]
    if a["owner"] != b["owner"]:
        return False
    if a["book"] != b["book"]:
        if verb != match(a, b) or not verb or evidence != [a["source"], b["source"]]:
            return False
    else:
        if len(evidence) != 1:
            return False
        line = evidence[0]
        if any(
            line[k] != n["source"][k]
            for n in (a, b)
            for k in ("book", "edition", "stamp", "document")
        ):
            return False
        x, y = a["term"], b["term"]
        if verb == "requires":
            m = NEEDS.fullmatch(line["text"])
            if (
                not m
                or (norm(m[1]), norm(m[2])) != (x, y)
                or a["kind"] != "concept"
                or b["kind"] != "concept"
            ):
                return False
            if nx.has_path(prereqs(g), t, s):
                return False
        elif (
            not fiction
            or a["kind"] != "character"
            or b["kind"] != "character"
            or (x, verb, y) not in PAIR.findall(line["text"])
        ):
            return False
    g.add_edge(
        s,
        t,
        key=verb,
        id=digest([s, verb, t]),
        source=s,
        target=t,
        label=verb,
        evidence=evidence,
    )
    return True


def prereqs(g):
    d = nx.DiGraph()
    d.add_nodes_from(g)
    d.add_edges_from((s, t) for s, t, k in g.edges(keys=True) if k == "requires")
    return d


def annotations(rows, item, term):
    result = []
    for row in rows:
        a = row.anchor
        if a["kind"] == "bookmark" or any(
            a[k] != item[k] for k in ("edition", "document", "stamp", "unit", "block")
        ):
            continue
        if norm(row.concept) == norm(term) or re.search(
            r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)", norm(a["quote"])
        ):
            result.append({"id": str(row.id), "kind": a["kind"]})
    return result[:10]


def extend(g, db, owner, book, q, now):
    b, _ = library(db, owner, book)
    items = facts(db, owner, book, q)
    byref = {i["ref"]: i for i in items}
    report = project(items, history(db, owner, book, q, items), story(db, owner, book))
    rows = db.execute(
        select(notes)
        .where(notes.c.owner == owner, notes.c.book == book)
        .order_by(notes.c.created.desc())
        .limit(500)
    ).all()

    def key(term, kind):
        return digest([owner, book, q.stamp, kind, norm(term)])

    added = 0

    def add(term, item, kind="concept", card=None):
        nonlocal added
        ident = key(term, kind)
        if ident in g or added >= 40:
            return
        card = card or {}
        due = card.get("due")
        definition = re.match(
            re.escape(term) + r" (?:is|means) (.+)", item["text"], re.IGNORECASE
        )
        g.add_node(
            ident,
            owner=owner,
            id=ident,
            book=str(book),
            title=b.title,
            kind=kind,
            term=term,
            definition=definition[1] if definition else None,
            source=item,
            method="named pair" if kind == "character" else "lexical candidate",
            validation="source verified",
            status=card.get("status", "unassessed"),
            quiz=card.get("quiz", [])[-20:],
            due=due,
            ready=bool(due and due <= now),
            memory=card.get("last"),
            notes=annotations(rows, item, term),
        )
        added += 1

    for card in memory(db, owner, book, q, report["concepts"][:40], now):
        if card["term"] in {
            "requires",
            "require",
            "depends",
            "attracts",
            "meets",
        } and not (card["quiz"] or card["last"]):
            continue
        add(card["term"], card["source"], card=card)
    for item in items:
        first = item["text"].split()[0].strip(".,:").casefold()
        if first in ALIASES or re.match(
            r"^\w+ (is|means|attracts|collect|use) ", item["text"], re.IGNORECASE
        ):
            add(first, item)
    for edge in report["relations"]:
        item = byref[edge["ref"]]
        x, y, v = edge["source"], edge["target"], edge["verb"]
        kind = "concept" if v == "requires" else "character"
        if kind == "character":
            add(x, item, kind)
            add(y, item, kind)
        link(g, key(x, kind), key(y, kind), v, [item], report["story"])


@router.post("/graph")
def graph(book: UUID, q: Scope, user: Principal, db: DB):
    owner = user[0].id
    lock(db, owner)
    now = datetime.now(UTC)
    g = nx.MultiDiGraph()
    extend(g, db, owner, book, q, now)
    previous = db.execute(
        select(maps.c.book, maps.c.document, maps.c.stamp)
        .where(maps.c.owner == owner, maps.c.book != book)
        .order_by(maps.c.at.desc())
        .limit(7)
    )
    seen = set()
    for row in previous:
        if row.book in seen:
            continue
        try:
            _, edition = library(db, owner, row.book)
            extend(
                g,
                db,
                owner,
                row.book,
                Scope(edition=edition, stamp=row.stamp, document=row.document),
                now,
            )
            seen.add(row.book)
        except Rejection:
            continue
    ordered = sorted(g)
    for i, s in enumerate(ordered):
        for t in ordered[i + 1 :]:
            a, b = g.nodes[s], g.nodes[t]
            verb = match(a, b)
            if verb:
                link(g, s, t, verb, [a["source"], b["source"]])
    d = prereqs(g)
    nodes = [
        {k: v for k, v in data.items() if k != "owner"}
        | {"requires": sorted(nx.descendants(d, s))}
        for s, data in g.nodes(data=True)
    ]
    result = jsonable_encoder(
        {
            "version": 1,
            "nodes": nodes,
            "edges": [data for _, _, data in g.edges(data=True)],
        }
    )
    # Keep only this document's evidence at rest. Cross-book links are derived.
    local = {n["id"] for n in nodes if n["book"] == str(book)}
    payload = {
        "version": 1,
        "nodes": [n | {"notes": []} for n in result["nodes"] if n["id"] in local],
        "edges": [e for e in result["edges"] if {e["source"], e["target"]} <= local],
    }
    values = {"payload": payload, "stamp": q.stamp, "at": func.clock_timestamp()}
    db.execute(
        insert(maps)
        .values(owner=owner, book=book, document=q.document, **values)
        .on_conflict_do_update(
            index_elements=["owner", "book", "document"], set_=values
        )
    )
    return result
