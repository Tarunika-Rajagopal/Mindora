from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend import identity
from backend.contracts import Account, Credentials, Error, Logout, Registration, Status
from backend.database import transaction
from backend.models import LoginSession, User

router = APIRouter(
    prefix="/api/v1",
    responses={i: {"model": Error} for i in (401, 403, 413, 415, 422, 429, 500, 503)},
)
DB = Annotated[Session, Depends(transaction, scope="function")]


def settings(request: Request):
    return request.app.state.settings


def current(request: Request, db: DB):
    return identity.authenticate(db, request.cookies.get(settings(request).cookie, ""))


Principal = Annotated[tuple[User, LoginSession], Depends(current, scope="function")]


def throttled(request, data):
    security = request.app.state.security
    security.limit(request.client.host if request.client else "unknown", data.email)
    return security


@router.get("/health/ready")
def ready(db: DB, request: Request, response: Response) -> Status:
    for table in (User, LoginSession):
        db.execute(select(table.id).limit(0))
    if settings(request).environment == "test":
        response.headers["X-Biblion-Test"] = "1"
    return Status(status="ready")


@router.post("/auth/register", status_code=202)
def register(data: Registration, request: Request, db: DB) -> Status:
    identity.register(db, throttled(request, data), data)
    return Status(status="registered")


@router.post("/auth/login")
def login(data: Credentials, request: Request, response: Response, db: DB) -> Account:
    config = settings(request)
    user, token = identity.login(
        db,
        throttled(request, data),
        data,
        request.cookies.get(config.cookie),
        config.lifetime,
    )
    response.set_cookie(
        config.cookie,
        token,
        max_age=config.lifetime,
        secure=config.secure,
        httponly=True,
        samesite="lax",
        path="/",
    )
    return Account.model_validate(user)


@router.get("/auth/me")
def me(principal: Principal) -> Account:
    return Account.model_validate(principal[0])


@router.post("/auth/logout")
def logout(
    request: Request, response: Response, db: DB, principal: Principal, payload: Logout
) -> Status:
    identity.logout(db, principal)
    config = settings(request)
    response.delete_cookie(
        config.cookie, secure=config.secure, httponly=True, samesite="lax", path="/"
    )
    return Status(status="signed_out")
