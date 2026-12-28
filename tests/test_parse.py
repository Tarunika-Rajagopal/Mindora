"""No provider network. Financial test records exist only on migration_test."""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from types import SimpleNamespace
from uuid import uuid4

import httpx
import pytest
from sqlalchemy import delete, select

from backend.contracts import Rejection
from backend.database import pool
from backend.ingestion.akshar import Policy, decode, execute, reconcile, reserve, submit
from backend.ingestion.quality import Invalid
from backend.localdb import local_url
from backend.models import usage
from tests.evaluate_documents import pdf


@pytest.fixture
def account():
    url = local_url("migration_test", owner=True)
    assert url.database == "biblion_migration_test" and url.port == 55432
    engine = pool(url)
    owner = uuid4()
    policy = Policy(True, uuid4().hex, 3, 90, 650, 1100, 3)

    def row():
        return SimpleNamespace(
            id=uuid4(),
            owner=owner,
            checksum=uuid4().hex * 2,
            kind="pdf",
            original=pdf("?!"),
            report={"units": [{"quality": "review", "warnings": [], "evidence": []}]},
        )

    try:
        yield engine, row, policy
    finally:
        with engine.begin() as c:
            c.execute(delete(usage).where(usage.c.owner == owner))
        engine.dispose()


def payload():
    return {
        "documents": [
            {
                "page_count": 1,
                "partial": False,
                "pages": [
                    {
                        "page_num": 1,
                        "blocks": [
                            {
                                "reading_order": 1,
                                "text": "Controlled result",
                                "layout_tag": "paragraph",
                            }
                        ],
                    }
                ],
            }
        ]
    }


@pytest.mark.parametrize(
    "bad",
    ["partial", "missing", "wrong", "repeated", "empty", "job_error", "document_error"],
)
def test_results(bad):
    result = payload()
    doc = result["documents"][0]
    page = doc["pages"][0]
    if bad == "job_error":
        result["status"] = "failed"
    elif bad == "document_error":
        doc["error"] = "invalid"
    elif bad == "partial":
        doc["partial"] = True
    elif bad == "missing":
        doc["pages"] = []
    elif bad == "wrong":
        page["page_num"] = 3
    elif bad == "empty":
        page["blocks"] = []
    else:
        page["blocks"] *= 2
    with pytest.raises(Invalid):
        decode(result)


def test_budget(account):
    engine, make, policy = account
    with pytest.raises(Rejection) as err:
        submit(engine, make(), 0, False, policy)
    assert err.value.code == "consent"
    for changes in (
        {"approved": False},
        {"key": ""},
        {"stage": 0},
        {"balance": 452},
        {"group_left": 2},
        {"development_left": 1},
        {"bound": 0},
        {"bound": 91, "stage": 100, "group_left": 100},
    ):
        with pytest.raises(Rejection):
            reserve(engine, make(), 0, replace(policy, **changes))

    def attempt(row):
        try:
            return reserve(engine, row, 0, policy)
        except Rejection:
            return None

    with ThreadPoolExecutor(2) as executor:
        result = list(executor.map(attempt, [make(), make()]))
    assert sum(r is not None for r in result) == 1


def test_contract(account, caplog):
    engine, make, policy = account
    row = make()
    requests = []

    def handle(request):
        requests.append(request.url.path)
        assert request.url.host == "api.sarvam.ai"
        assert request.headers["api-subscription-key"] == policy.key
        if request.method == "POST":
            assert request.headers["Idempotency-Key"]
            assert b"%PDF-" in request.content and b"page.pdf" in request.content
            return httpx.Response(200, json={"job_id": "fixture-job"})
        if request.url.path.endswith("/status"):
            return httpx.Response(200, json={"status": "completed"})
        return httpx.Response(200, json=payload())

    transport = httpx.MockTransport(handle)
    submit(engine, row, 0, True, policy, transport, lambda _: None)
    assert row.report["units"][0]["evidence"][0]["raw"] == "Controlled result"
    assert requests == [
        "/doc-ai/v1/job/parse",
        "/doc-ai/v1/job/fixture-job/status",
        "/doc-ai/v1/job/fixture-job/results",
    ]
    with engine.connect() as c:
        saved = c.execute(select(usage).where(usage.c.doc == row.id)).one()
    assert saved.confirmed is None and saved.status == "received"
    assert policy.key not in repr(saved) + caplog.text + repr(policy)
    assert "Controlled result" not in repr(saved)
    with pytest.raises(Rejection):
        reserve(engine, row, 0, policy)
    reconcile(engine, saved.id, 1)
    assert reserve(engine, make(), 0, replace(policy, bound=2)).reserved == 2


@pytest.mark.parametrize(
    "failure",
    [
        401,
        429,
        500,
        "upload",
        "timeout",
        "failed",
        "unexpected",
        "recover",
        "partially_completed",
    ],
)
def test_uncertain(account, failure):
    engine, make, policy = account
    row = make()
    op = reserve(engine, row, 0, policy)
    calls = []

    def handler(req):
        calls.append(req.method)
        if failure == "upload":
            raise httpx.WriteTimeout("simulated")
        if type(failure) is int:
            return httpx.Response(failure)
        if req.method == "POST":
            return httpx.Response(200, json={"job_id": "known"})
        if failure == "recover":
            if len(calls) == 2:
                raise httpx.ReadTimeout("simulated")
            return httpx.Response(
                200, json=payload() if len(calls) == 4 else {"status": "completed"}
            )
        return httpx.Response(
            200, json={"status": "running" if failure == "timeout" else failure}
        )

    transport = httpx.MockTransport(handler)
    with pytest.raises(Rejection):
        execute(engine, op, policy, b"synthetic", transport, lambda _: None)
    with engine.connect() as c:
        latest = c.execute(select(usage).where(usage.c.id == op.id)).one()
    assert latest.status == "unknown" and latest.confirmed is None
    with pytest.raises(Rejection):
        reserve(engine, make(), 0, policy)
    if failure == "timeout":
        assert len(calls) == 6
    if failure == "recover":
        retry = reserve(engine, row, 0, policy)
        assert retry.job == "known"
        execute(engine, retry, policy, b"", transport, lambda _: None)
    if not latest.job:
        with pytest.raises(Rejection):
            reserve(engine, row, 0, policy)
    assert calls.count("POST") == 1
