import asyncio
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from io import BytesIO
from uuid import UUID, uuid4

import pytest
from PIL import Image
from sqlalchemy import text, update
from sqlalchemy.exc import IntegrityError

from backend.contracts import Rejection
from backend.ingestion.api import validate as check_file
from backend.ingestion.extract import process
from backend.ingestion.quality import Invalid, observation, validate
from backend.ingestion.sandbox import run
from backend.ingestion.worker import recover, work
from backend.models import documents as d
from tests.evaluate_documents import OTHER, SAMPLE, epub, image, pdf
from tests.test_identity import api as identity_api
from tests.test_identity import client, details, login, register

api = identity_api


@pytest.mark.parametrize(
    "name,mime,data",
    [
        ("wrong.txt", "text/plain", b"test"),
        ("fake.pdf", "application/pdf", b"no"),
        ("fake.pdf", "image/jpeg", b"%PDF-"),
        ("../bad.pdf", "application/pdf", b"%PDF-"),
        ("C:\\bad.jpg", "image/jpeg", b"no"),
        ("large.pdf", "application/pdf", b"%PDF-" + bytes(5242880)),
    ],
)
def test_reject_file(name, mime, data):
    with pytest.raises(Rejection):
        check_file(name, mime, data)


@pytest.mark.parametrize(
    "extra",
    [
        ("../x", "a"),
        ("/abs", "a"),
        ("C:/x", "a"),
        ("large", "a" * 600000),
        ("META-INF/encryption.xml", "x"),
    ],
)
def test_archive(extra):
    with pytest.raises(Invalid):
        process(epub(extra), "epub")


def test_reflow():
    first, second = process(epub(), "epub")["units"]
    assert [first["chapter"], second["chapter"]] == ["a", "b"]
    assert first["printed"] is second["printed"] is None
    assert "hidden" not in str(first) and first["quality"] == "review"
    assert "தமிழ்" in second["evidence"][0]["normalized"]
    assert "    wait()" in second["evidence"][0]["raw"]
    with pytest.raises(Invalid):
        validate([first], 2)
    with pytest.raises(Invalid):
        validate([first, first], 2)


def test_extraction():
    units = process(pdf(SAMPLE, image(OTHER), "", SAMPLE), "pdf")["units"]
    assert [x["location"] for x in units] == ["pdf:1", "pdf:2", "pdf:3", "pdf:4"]
    assert units[0]["evidence"][0]["raw"].strip() == SAMPLE
    assert units[1]["evidence"][1]["method"] == "ocr"
    assert OTHER in units[1]["evidence"][1]["raw"]
    assert "visually blank" in units[2]["warnings"]
    assert "repeated text" in units[3]["warnings"]
    col = process(pdf(((20, 50, "North line"), (340, 50, "East line"))), "pdf")
    assert col["units"][0]["quality"] == "review"
    assert observation("ocr", "fixture", [{"text": OTHER}])["issues"]
    for ext, raw in [("jpeg", image(angle=True)), ("png", image(noise=True))]:
        o = process(raw, ext)["units"][0]["evidence"][0]
        assert o["blocks"][0]["box"] and o["raw"] == SAMPLE
        assert o["preprocessing"]


def test_damaged():
    buf = BytesIO()
    Image.new("L", (6001, 10)).save(buf, "PNG")
    for kind, data in [
        ("pdf", pdf(SAMPLE, encrypted=True)),
        ("pdf", b"%PDF-junk"),
        ("pdf", pdf(*([""] * 33))),
        ("png", buf.getvalue()),
        ("epub", b"PK\x03\x04invalid"),
    ]:
        with pytest.raises(Invalid):
            run(data, kind, True)


def test_attachment(api, caplog, monkeypatch):
    monkeypatch.delenv("AKSHAR_SPENDING", raising=False)
    engine = api.state.engine

    async def test():
        async with client(api) as a, client(api) as b:
            accounts = []
            for c in (a, b):
                creds = details()
                await register(c, creds)
                accounts.append((await login(c, creds)).json())
            books = "/api/v1/library/books"
            book = (await a.post(books + "/manual", json={"title": "Original"})).json()
            path = books + "/" + book["id"] + "/documents"
            raw = pdf("Secret synthetic paragraph.", "", title="Other")

            async def upload(c=a, permission="local", body=raw):
                return await c.post(
                    path,
                    files={"file": ("upload.pdf", body, "application/pdf")},
                    data={"permission": permission},
                )

            assert (await upload(b)).status_code == 404
            assert (await upload(permission="no")).status_code == 403
            assert (await upload(body=bytes(5400000))).status_code == 413
            doc = (await upload()).json()
            assert doc["checksum"] == sha256(raw).hexdigest()
            assert doc["id"] == (await upload()).json()["id"]
            assert (await a.get(books)).json() == [book]
            key = "/api/v1/documents/" + doc["id"]
            assert (await a.get(key + "/original")).content == raw
            for url in (key, key + "/original", path):
                assert (await b.get(url)).status_code == 404
            for action in ("remove", "cancel", "external", "correct", "retry"):
                assert (await b.post(key, json={"action": action})).status_code == 404

            async def change(action, **kw):
                return await a.post(key, json={"action": action, **kw})

            assert (await change("cancel")).json()["state"] == "cancelled"
            assert (await change("retry")).json()["state"] == "queued"
            with engine.begin() as conn:
                conn.execute(
                    update(d)
                    .where(d.c.id == UUID(doc["id"]))
                    .values(
                        state="running",
                        started=datetime.now(UTC) - timedelta(minutes=8),
                    )
                )
                recover(conn)
            assert (await a.get(key)).json()["state"] == "failed"
            assert (await change("retry")).status_code == 200
            assert work(engine)
            assert (await a.get(key)).json()["state"] == "confirm"
            assert (await change("confirm")).json()["state"] == "review"
            assert (await change("external", index=1)).status_code == 403
            assert (await change("external", index=1, consent=True)).status_code == 409
            assert (
                await change("correct", index=1, text="Owner transcription")
            ).status_code == 200
            assert (await a.get(key)).json()["units"][1]["method"] == "correction"
            assert (await b.get(key)).status_code == 404
            second = (await upload(body=pdf(OTHER))).json()
            assert second["id"] != doc["id"] and len((await a.get(path)).json()) == 2
            with engine.begin() as conn:
                assert not conn.scalar(
                    text("select has_table_privilege('documents','TRUNCATE,UPDATE')")
                )
                assert not conn.scalar(
                    text("select has_column_privilege('documents','original','UPDATE')")
                )
                assert not conn.scalar(
                    text("select has_table_privilege('parse_usage','DELETE,TRUNCATE')")
                )
                with pytest.raises(IntegrityError) as err, conn.begin_nested():
                    conn.execute(
                        d.insert().values(
                            id=uuid4(),
                            book=UUID(book["id"]),
                            owner=UUID(accounts[1]["id"]),
                            name="test",
                            kind="pdf",
                            original=raw,
                            size=len(raw),
                            checksum=doc["checksum"],
                            state="queued",
                        )
                    )
                assert err.value.orig.sqlstate == "23503"
            assert (await change("remove")).status_code == 200
            assert (await a.get(key)).status_code == 404
            assert (
                await a.post(
                    "/api/v1/documents/" + second["id"], json={"action": "remove"}
                )
            ).status_code == 200
            assert (await a.get(path)).json() == []
            assert "Secret synthetic" not in caplog.text

    asyncio.run(test())
