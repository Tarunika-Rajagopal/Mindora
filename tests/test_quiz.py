import asyncio
from uuid import uuid4

import pytest
from sqlalchemy import text

from backend.ingestion.worker import work
from backend.quiz import candidate, difficulty, score, validate
from tests.test_identity import api as fixture
from tests.test_reading import account, claim, client, pdf

api = fixture
LINES = [
    "Water flows east.",
    "Plants use sunlight to produce food.",
    "Gravity attracts masses.",
    "Roots require water.",
    "Leaves collect sunlight.",
    "Mira meets Ravi.",
    "Ravi leaves town.",
]


async def setup(api, a, title="River", last=5):
    lib = "/api/v1/library/books"
    key = (await a.post(lib + "/manual", json={"title": title, "pages": 7})).json()[
        "id"
    ]
    path = "/api/v1/reading/" + key
    doc = (
        await a.post(
            lib + "/" + key + "/documents",
            files={"file": ("Lessons.pdf", pdf(*LINES), "application/pdf")},
            data={"permission": "local"},
        )
    ).json()["id"]
    assert work(api.state.engine)
    file = path + "/files/" + doc
    stamp = (await a.get(file)).json()["stamp"]
    scope = {
        "edition": (await a.get(path)).json()["edition"],
        "stamp": stamp,
        "document": doc,
    }
    assert (
        await a.post(
            file + "/position", json={"unit": last, "revision": 0, "stamp": stamp}
        )
    ).status_code == 200
    ev = claim(**scope, last=last)
    assert (await a.post(path + "/events", json=ev)).status_code == 200
    return path, scope, ev


@pytest.mark.parametrize(
    ("values", "label"),
    [
        ([], "standard"),
        ([True], "standard"),
        ([False, None], "supported"),
        ([False, False], "supported"),
        ([True, True], "challenge"),
    ],
)
def test_level(values, label):
    assert difficulty([{"correct": x} for x in values]) == label


@pytest.mark.parametrize("form", ["choice", "short", "describe"])
def test_candidate(form):
    item = {
        "stamp": "a" * 64,
        "unit": 1,
        "location": "pdf:1",
        "block": 0,
        "ref": "x",
        "text": LINES[0],
    }
    c = candidate(item, form, "Fiction", "supported")
    validate(item, c)
    assert c["key"] == "east"
    assert score(c, " EAST ", "written")[0] is (None if form == "describe" else True)
    assert score(c, "west", "written")[0] is (None if form == "describe" else False)
    assert score(c, "", "skip")[0] is None
    with pytest.raises(ValueError):
        validate(item, c | {"key": "west"})
    with pytest.raises(ValueError):
        validate(item, c | {"options": ["east", "east"]})


def test_quiz(api):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            path, q, ev = await setup(api, a)
            url = path + "/quiz"
            assert (await b.post(url, json=q)).status_code == 404
            for opts in ({"interval": 6}, {"basis": "session"}, {"basis": "chapter"}):
                assert not (await a.post(url, json=q | opts)).json()["question"]
            r = (await a.post(url, json=q)).json()
            assert r["eligible"] == 5 and r["question"]["form"] == "short"
            assert "Ravi" not in str(r)
            answer = q | {
                "question": r["question"]["id"],
                "response": "west",
                "method": "voice",
                "confirmed": True,
            }
            assert (
                await a.post(url + "/answer", json=answer | {"confirmed": False})
            ).status_code == 422
            assert (await b.post(url + "/answer", json=answer)).status_code == 404
            for _ in range(2):
                result = (await a.post(url + "/answer", json=answer)).json()
                assert len(result["history"]) == 1 and result["level"] == "supported"
                assert result["history"][0]["method"] == "voice"
                assert result["question"]["form"] == "choice"
            assert (
                await a.post(url + "/answer", json=answer | {"response": "east"})
            ).status_code == 409
            assert (
                await a.post(
                    path + "/events",
                    json={
                        "id": str(uuid4()),
                        "confirmed": True,
                        "undo": ev["id"],
                        "edition": q["edition"],
                    },
                )
            ).status_code == 200
            assert (await a.post(url, json=q)).json()["history"] == []
            with api.state.engine.connect() as c:
                assert not c.scalar(
                    text("select has_table_privilege('quiz_attempts','UPDATE,DELETE')")
                )

    asyncio.run(run())


if __name__ == "__main__":
    from pathlib import Path

    Path(".local/stage7/Lessons.pdf").write_bytes(pdf(*LINES))
