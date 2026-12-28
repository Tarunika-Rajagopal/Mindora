import asyncio

import httpx
import pytest
from pydantic import ValidationError

from backend.main import app, create_app


def test_process_health():
    async def request():
        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test"
        ) as client:
            return await client.get("/health")

    response = asyncio.run(request())
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_optional_settings(monkeypatch):
    for key in ("APP_NAME", "DATABASE_URL", "SARVAM_API_KEY"):
        monkeypatch.delenv(key, raising=False)
    assert create_app().title == "BIBLION"


def test_blank_name(monkeypatch):
    monkeypatch.setenv("APP_NAME", " ")
    with pytest.raises(ValidationError):
        create_app()
