from typing import Annotated, Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    SecretStr,
    StringConstraints,
    field_validator,
)


class Credentials(BaseModel):
    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)
    email: EmailStr
    password: SecretStr = Field(min_length=15, max_length=256)

    @field_validator("password")
    @classmethod
    def safe_size(cls, value):
        raw = value.get_secret_value()
        if not raw.strip() or len(raw.encode()) > 1024:
            raise ValueError("Invalid password")
        return value

    @field_validator("email")
    @classmethod
    def normalize(cls, value):
        email = value.lower()
        if len(email) > 254:
            raise ValueError("Invalid email")
        return email


class Registration(Credentials):
    display_name: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=80,
            pattern=r"^[^\x00-\x1f\x7f]+$",
        ),
    ]


class Logout(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Account(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    display_name: str
    email: EmailStr


class Status(BaseModel):
    status: Literal["ok", "ready", "registered", "signed_out"]


class Error(BaseModel):
    code: str
    message: str
    request_id: UUID


class Rejection(Exception):
    def __init__(self, status, code, message):
        self.status = status
        self.code = code
        self.message = message
