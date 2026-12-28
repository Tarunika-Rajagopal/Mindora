import asyncio
from uuid import uuid4

import networkx as nx

from backend.graph import link, match, prereqs
from tests.test_identity import api as fixture
from tests.test_quiz import account, client, setup

api = fixture


def test_resolution():
    def n(x, b=1, d=None):
        return {"kind": "concept", "term": x, "book": b, "definition": d}

    assert match(n("Water"), n("WATER", 2)) == "shared term"
    assert match(n("Water"), n("நீர்", 2)) == "possible synonym"
    assert match(n("car"), n("automobile", 2)) == "possible synonym"
    assert match(n("bank", 1, "land"), n("bank", 2, "lender")) == "compare definitions"
    assert not match(n("car"), n("cart", 2))


def test_edges():
    g = nx.MultiDiGraph()
    base = {"book": "b", "edition": "e", "document": "d", "stamp": "s"}
    for x in "abc":
        g.add_node(x, term=x, owner=1, book="b", kind="concept", source=base)

    def add(a, b, line, **kw):
        return link(g, a, b, "requires", [base | {"text": line} | kw])

    assert not add("a", "z", "a requires z")
    assert not add("a", "b", "a likes b")
    assert not add("a", "b", "a requires b", stamp="x")
    assert add("a", "b", "a requires b")
    assert not add("a", "b", "a requires b")
    assert add("b", "c", "b requires c")
    assert not add("c", "a", "c requires a")
    assert nx.descendants(prereqs(g), "a") == {"b", "c"}


def test_personal(api):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            path, q, ev = await setup(api, a)
            assert (await b.post(path + "/graph", json=q)).status_code == 404
            for kind in ["note", "highlight"]:
                assert (
                    await a.post(
                        path + "/study/notes",
                        json=q
                        | {
                            "unit": 1,
                            "kind": kind,
                            "concept": "water",
                            "body": "private",
                        },
                    )
                ).status_code == 200

            async def get():
                return (await a.post(path + "/graph", json=q)).json()

            review = q | {
                "id": str(uuid4()),
                "revision": 0,
                "term": "water",
                "rating": 3,
            }
            assert (await a.post(path + "/memory/rate", json=review)).status_code == 200
            r = await get()
            water = next(n for n in r["nodes"] if n["term"] == "water")
            assert water["memory"] == review["id"] and water["due"]
            assert r == await get()
            nodes = {x["term"]: x for x in r["nodes"]}
            assert len(nodes) == len(r["nodes"]) == 6
            assert {t: n["source"]["unit"] for t, n in nodes.items()} == {
                "water": 1,
                "sunlight": 2,
                "gravity": 3,
                "plants": 2,
                "leaves": 5,
                "roots": 4,
            }
            assert len(nodes["water"]["notes"]) == 2 and "private" not in str(r)
            assert nodes["roots"]["requires"] == [nodes["water"]["id"]]
            assert len(r["edges"]) == 1
            path2, q2, _ = await setup(api, a, "Other")
            r = (await a.post(path2 + "/graph", json=q2)).json()
            assert len({n["id"] for n in r["nodes"]}) == 12
            assert len({e["id"] for e in r["edges"]}) == len(r["edges"]) == 8
            assert sum(e["label"] == "shared term" for e in r["edges"]) == 6
            assert (
                await a.post(
                    path + "/events",
                    json={
                        "edition": q["edition"],
                        "undo": ev["id"],
                        "confirmed": True,
                        "id": str(uuid4()),
                    },
                )
            ).status_code == 200
            assert len((await a.post(path2 + "/graph", json=q2)).json()["nodes"]) == 6

    asyncio.run(run())


def test_story(api):
    async def run():
        async with client(api) as a:
            await account(a)
            for last in [5, 7]:
                path, q, _ = await setup(api, a, "Story" + str(last), last)
                assert (
                    await a.post(
                        "/api/v1/library/books/" + path.split("/")[-1] + "/insights",
                        json={"override": "Fiction"},
                    )
                ).status_code == 200
                r = (await a.post(path + "/graph", json=q)).json()
                assert ("Ravi" in str(r)) == (last == 7)
                assert any(e["label"] == "meets" for e in r["edges"]) == (last == 7)

    asyncio.run(run())
