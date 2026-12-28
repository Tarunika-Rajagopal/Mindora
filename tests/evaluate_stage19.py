"""Offline evaluation against the isolated test database."""

import asyncio
import statistics
from math import ceil
from threading import Event, Thread
from time import perf_counter
from uuid import uuid4

import psutil
from sqlalchemy import text

from backend.config import Settings
from backend.ingestion.worker import work
from backend.main import create_app
from backend.quiz import candidate
from backend.tutor import Query, build, retrieve
from tests.test_reading import account, claim, client, pdf

PASSAGES = [
    "Call me Ishmael.",
    "It was the best of times, it was the worst of times.",
    "It is a truth universally acknowledged, that a single man in possession of a good fortune, must be in want of a wife.",
    "Alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to do.",
]
QUESTIONS = [
    "What name does Ishmael give?",
    "What was the best of times?",
    "Who is in want of a wife?",
    "Where was Alice sitting by her sister?",
    "What is the price of copper?",
    "Who painted the ceiling?",
]


def quality():
    items = build([({"unit": i + 1}, s) for i, s in enumerate(PASSAGES)])
    outcomes = []
    for question in QUESTIONS:
        hits = retrieve(Query(edition="0" * 64, question=question), items)
        if hits:
            assert PASSAGES[hits[0]["unit"] - 1] == hits[0]["text"]
        outcomes.append(hits[0]["unit"] if hits else None)
    print("Literature expected 1 2 3 4 None None, observed", outcomes)
    for i, s in enumerate(PASSAGES):
        item = {
            "text": s,
            "ref": "1" * 64,
            "unit": i + 1,
            "location": "opening",
            "block": 0,
            "stamp": "0" * 64,
        }
        q = candidate(item, "short", "General", "standard")
        if q:
            assert (
                q["prompt"]
                .removeprefix("Restore the exact missing word · ")
                .replace("____", q["key"])
                .casefold()
                == s.casefold()
            )
        print("quiz", i + 1, q["key"] if q else None)


async def bench():
    app = create_app(Settings(environment="test"))
    with app.state.engine.connect() as con:
        assert con.scalar(text("select current_database()")) == "biblion_test"
    timings = {}

    async def measure(label, c, path, **kw):
        start = perf_counter()
        r = await c.post(path, **kw)
        assert r.status_code < 300, (path.split("/")[-1], r.status_code)
        timings.setdefault(label, []).append(1000 * (perf_counter() - start))
        return r.json()

    async with client(app) as a, client(app) as b:
        await account(a)
        await account(b)
        pairs = []
        for n, c in [(2, a), (12, a), (32, b)]:
            lib = "/api/v1/library/books"
            key = (
                await c.post(lib + "/manual", json={"title": f"Bench {n}", "pages": n})
            ).json()["id"]
            file = pdf(
                *[f"Water flows east. Observation number {i}." for i in range(n)]
            )
            start = perf_counter()
            doc = (
                await c.post(
                    lib + "/" + key + "/documents",
                    files={"file": ("sample.pdf", file, "application/pdf")},
                    data={"permission": "local"},
                )
            ).json()["id"]
            assert work(app.state.engine)
            path = "/api/v1/reading/" + key
            loc = path + "/files/" + doc
            meta = (await c.get(loc)).json()
            print(
                "ingest pages bytes ms",
                n,
                len(file),
                round((perf_counter() - start) * 1000),
            )
            scope = {
                "document": doc,
                "stamp": meta["stamp"],
                "edition": (await c.get(path)).json()["edition"],
            }
            assert (
                await c.post(
                    loc + "/position",
                    json={"revision": 0, "stamp": meta["stamp"], "unit": n},
                )
            ).status_code == 200
            assert (
                await c.post(path + "/events", json=claim(last=n, **scope))
            ).status_code == 200
            for _ in range(4):
                result = await measure(
                    "ask",
                    c,
                    path + "/ask",
                    json=scope | {"question": "Where does water flow?"},
                )
                assert result["sources"]
                assert (await measure("graph", c, path + "/graph", json=scope))["nodes"]
                assert (
                    await measure(
                        "dashboard", c, "/api/v1/dashboard", json={"books": [key]}
                    )
                )["books"][0]["documents"][0]["coverage"]["unique"] == n
            with app.state.engine.connect() as con:
                for _ in range(10):
                    start = perf_counter()
                    assert con.scalar(
                        text("select count(*) from reading_events where book=:id"),
                        {"id": key},
                    )
                    timings.setdefault("SQL", []).append(
                        1000 * (perf_counter() - start)
                    )
            if n != 2:
                pairs.append((c, path, scope))
        start = perf_counter()
        for _ in range(10):
            results = await asyncio.gather(
                *(
                    measure(
                        "workflow", c, p + "/workflow", json=q | {"id": str(uuid4())}
                    )
                    for c, p, q in pairs
                )
            )
            assert all(r["decision"] == "accepted" for r in results)
        print("workflow requests/sec", round(20 / (perf_counter() - start), 2))
    for k, v in timings.items():
        print(
            k,
            len(v),
            "median,p95,max ms",
            *[
                round(x, 2)
                for x in (
                    statistics.median(v),
                    sorted(v)[ceil(0.95 * len(v)) - 1],
                    max(v),
                )
            ],
        )
    app.state.engine.dispose()


def main():
    proc = psutil.Process()
    stop = Event()
    samples = []

    def monitor():
        while not stop.wait(0.1):
            samples.append((proc.memory_info().rss / 2**20, proc.cpu_percent()))

    worker = Thread(target=monitor, daemon=True)
    worker.start()
    start = perf_counter()
    try:
        quality()
        asyncio.run(bench())
    finally:
        stop.set()
        worker.join()
        print(
            "seconds",
            round(perf_counter() - start, 2),
            "peak RSS MiB and CPU percent",
            *[round(max(s), 1) for s in zip(*samples, strict=True)],
        )


if __name__ == "__main__":
    main()
