from fastapi import Request
from sqlalchemy import create_engine
from sqlalchemy.orm import Session


def pool(url):
    return create_engine(
        url,
        pool_size=5,
        max_overflow=5,
        pool_timeout=4,
        pool_pre_ping=True,
        hide_parameters=True,
        connect_args={
            "connect_timeout": 3,
            "options": "-c timezone=UTC -c statement_timeout=5000",
        },
    )


def transaction(request: Request):
    with Session(request.app.state.engine, expire_on_commit=False) as db, db.begin():
        yield db
