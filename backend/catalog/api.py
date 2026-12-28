from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Path, Request
from pydantic import BaseModel, ConfigDict

from backend.catalog import library
from backend.catalog.domain import Manual, Query, View
from backend.catalog.search import Results, Search
from backend.contracts import Error
from backend.routes import DB, Principal

router = APIRouter(
    prefix="/api/v1",
    tags=["Metadata"],
    responses={
        i: {"model": Error} for i in (401, 403, 404, 409, 413, 415, 422, 429, 503)
    },
)


class Choice(BaseModel):
    model_config = ConfigDict(extra="forbid")
    candidate_id: UUID


def catalog(request: Request):
    return request.app.state.catalog


Engine = Annotated[Search, Depends(catalog)]


@router.post("/books/search")
def search(query: Query, principal: Principal, engine: Engine) -> Results:
    return engine.search(principal[0].id, query)


@router.post("/library/books", status_code=201)
def select_book(choice: Choice, principal: Principal, db: DB, engine: Engine) -> View:
    owner = principal[0].id
    return library.add(db, owner, engine.resolve(owner, choice.candidate_id))


@router.post("/library/books/manual", status_code=201)
def manual(data: Manual, principal: Principal, db: DB) -> View:
    return library.add(db, principal[0].id, library.manual_entry(data))


@router.get("/library/books")
def books(principal: Principal, db: DB) -> list[View]:
    return library.listing(db, principal[0].id, 1)


@router.get("/library/books/page/{page}")
def more(
    page: Annotated[int, Path(ge=1, le=100000)], principal: Principal, db: DB
) -> list[View]:
    return library.listing(db, principal[0].id, page)


@router.get("/library/books/{key}")
def book(key: UUID, principal: Principal, db: DB) -> View:
    return library.get(db, principal[0].id, key)
