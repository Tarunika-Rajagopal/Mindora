import os
from typing import Literal
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, Field, SecretStr, model_validator
from sqlalchemy import make_url
from sqlalchemy.exc import ArgumentError

from backend.localdb import local_url


class Settings(BaseModel):
    model_config = ConfigDict(frozen=True, hide_input_in_errors=True)
    app_name: str = Field(default="BIBLION", pattern=r"\S")
    environment: Literal["development", "test", "production"] = "development"
    origin: str = "http://127.0.0.1:3000"
    database: SecretStr | None = None
    lifetime: int = Field(default=28800, ge=60, le=86400)
    metadata_ttl: int = Field(default=300, ge=1, le=1800)
    open_library_contact: str | None = None

    @property
    def secure(self):
        return self.environment == "production"

    @property
    def cookie(self):
        return "__Host-biblion" if self.secure else "biblion_local"

    @model_validator(mode="after")
    def validate_boundary(self):
        if not self.secure:
            if self.origin != "http://127.0.0.1:3000" or self.database:
                raise ValueError(
                    "Local mode uses the isolated cluster and loopback only"
                )
            return self
        try:
            parts = urlsplit(self.origin)
            url = make_url(self.database.get_secret_value()) if self.database else None
            ok = (
                parts.scheme == "https"
                and parts.hostname
                and not parts.username
                and self.origin == "https://" + parts.netloc
                and url
                and url.drivername == "postgresql+psycopg"
                and url.password
                and url.host
                and url.database
                and url.username
                and url.username not in {"postgres", "foundation"}
                and url.query.get("sslmode") == "verify-full"
            )
        except (ValueError, ArgumentError, TypeError):
            ok = False
        if not ok:
            raise ValueError(
                "Production requires trusted HTTPS origin and verified database TLS"
            )
        return self

    def url(self):
        if self.database:
            return make_url(self.database.get_secret_value())
        return local_url("test" if self.environment == "test" else "dev")

    @classmethod
    def load(cls):
        return cls(
            metadata_ttl=os.getenv("METADATA_CACHE_SECONDS", "300"),
            open_library_contact=os.getenv("OPEN_LIBRARY_CONTACT") or None,
            app_name=os.getenv("APP_NAME", "BIBLION"),
            environment=os.getenv("APP_ENV", "development"),
            origin=os.getenv("FRONTEND_ORIGIN", "http://127.0.0.1:3000"),
            database=os.getenv("DATABASE_URL") or None,
            lifetime=os.getenv("SESSION_SECONDS", "28800"),
        )
