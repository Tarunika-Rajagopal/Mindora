"""BIBLION identity API."""

import asyncio
import logging
import re
from contextlib import asynccontextmanager
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from starlette.exceptions import HTTPException
from starlette.formparsers import MultiPartParser
from starlette.requests import ClientDisconnect

from backend.catalog.api import router as catalog_routes
from backend.catalog.providers import OpenLibrary
from backend.catalog.search import Search
from backend.config import Settings
from backend.contracts import Error, Rejection
from backend.dashboard import router as dashboard_routes
from backend.database import pool
from backend.gateway import router as gateway_routes
from backend.graph import router as graph_routes
from backend.ingestion.api import router as document_routes
from backend.insights.api import router as insight_routes
from backend.learning import router as learning_routes
from backend.memory import router as memory_routes
from backend.planner.api import router as planner_routes
from backend.practice import router as practice_routes
from backend.quiz import router as quiz_routes
from backend.reading.api import router as reader_routes
from backend.recovery import router as recovery_routes
from backend.routes import router
from backend.security import Security
from backend.study import router as study_routes
from backend.tutor import router as tutor_routes
from backend.voice import router as voice_routes


def reject(request, status, code, message):
    body = Error(code=code, message=message, request_id=request.state.trace)
    return JSONResponse(body.model_dump(mode="json"), status_code=status)


def create_app(config=None):
    config = config or Settings.load()

    @asynccontextmanager
    async def lifespan(app):
        try:
            yield
        finally:
            if app.state.engine is not None:
                app.state.engine.dispose()

    app = FastAPI(title=config.app_name, lifespan=lifespan, debug=False)
    app.state.settings = config
    app.state.catalog = Search(
        [OpenLibrary(config.open_library_contact)], config.metadata_ttl
    )
    app.state.security = Security()
    app.state.uploads = asyncio.Semaphore(2)
    # All requests are bounded by the middleware before multipart parsing.
    MultiPartParser.spool_max_size = 5308416
    try:
        app.state.engine = pool(config.url())
    except FileNotFoundError:
        app.state.engine = None

    @app.exception_handler(RequestValidationError)
    async def invalid(request, exc):
        if request.url.path.startswith("/api/v1/reading"):
            return reject(
                request,
                422,
                "invalid_reading",
                "Check the range, duration, date and confirmation.",
            )
        if request.url.path.startswith("/api/v1/plans"):
            error = exc.errors()[0]
            message = (
                str(error["msg"])[:150]
                if error["type"] == "value_error"
                else "Check planner fields, dates, limits and units."
            )
            return reject(request, 422, "invalid_plan", message)
        if "/documents" in request.url.path:
            return reject(
                request,
                422,
                "invalid_document",
                "Check document fields and permissions.",
            )
        if request.url.path.startswith(("/api/v1/books", "/api/v1/library")):
            fields = {str(e["loc"][-1]) for e in exc.errors() if e["loc"]}
            if "isbn" in fields:
                return reject(
                    request,
                    422,
                    "invalid_isbn",
                    "Check the ISBN length and checksum or search by title.",
                )
            return reject(
                request,
                422,
                "invalid_metadata",
                "Check the search, book details and publication date.",
            )
        return reject(
            request,
            422,
            "invalid_input",
            "Check your details. Use a valid email and a password of 15–256 characters.",
        )

    @app.exception_handler(HTTPException)
    async def http_error(request, exc):
        return reject(
            request, exc.status_code, "request_error", "Request not supported."
        )

    @app.exception_handler(Rejection)
    async def denied(request, exc):
        return reject(request, exc.status, exc.code, exc.message)

    async def guarded(request, call_next):
        if request.url.path.startswith("/api/"):
            origin = request.headers.getlist("origin")
            if origin and origin != [config.origin]:
                return reject(request, 403, "origin", "Request not allowed.")
            if request.method not in {"GET", "HEAD"}:
                if (
                    origin != [config.origin]
                    or request.headers.get("x-biblion-request") != "1"
                ):
                    return reject(request, 403, "csrf", "Request not allowed.")
                upload = bool(
                    request.method == "POST"
                    and re.fullmatch(
                        r"/api/v1/library/books/[a-fA-F0-9-]+/documents",
                        request.url.path,
                    )
                )
                if request.headers.get("content-type", "").split(";")[0].strip() != (
                    "multipart/form-data" if upload else "application/json"
                ):
                    return reject(
                        request,
                        415,
                        "media_type",
                        "Multipart required." if upload else "JSON required.",
                    )
                chunks = []
                size = 0
                async for chunk in request.stream():
                    size += len(chunk)
                    if size > (
                        5308416
                        if upload
                        else 2001000
                        if re.fullmatch(
                            r"/api/v1/reading/[a-fA-F0-9-]+/voice/listen",
                            request.url.path,
                        )
                        else 8192
                    ):
                        return reject(request, 413, "size", "Request too large.")
                    chunks.append(chunk)
                request._body = b"".join(chunks)
            if request.url.query:
                return reject(
                    request, 422, "invalid_input", "Query parameters are not accepted."
                )
            if app.state.engine is None:
                return reject(
                    request, 503, "unavailable", "Service temporarily unavailable."
                )
        return await call_next(request)

    @app.middleware("http")
    async def boundary(request: Request, call_next):
        request.state.trace = uuid4()
        try:
            if request.method == "POST" and request.url.path.endswith("/documents"):
                if app.state.uploads.locked():
                    return reject(
                        request, 429, "busy", "Uploads busy. Try again shortly."
                    )
                async with app.state.uploads, asyncio.timeout(45):
                    response = await guarded(request, call_next)
            else:
                response = await guarded(request, call_next)
        except TimeoutError:
            response = reject(request, 408, "timeout", "Request timed out.")
        except SQLAlchemyError:
            response = reject(
                request, 503, "unavailable", "Service temporarily unavailable."
            )
        except ClientDisconnect:
            response = reject(request, 400, "interrupted", "Request interrupted.")
        # Final ASGI boundary: unexpected failures must not print request data.
        except Exception:  # noqa: BLE001
            response = reject(
                request, 500, "internal", "Request could not be completed."
            )
        response.headers["X-Request-ID"] = str(request.state.trace)
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        logging.getLogger("biblion").log(
            logging.WARNING if response.status_code >= 400 else logging.INFO,
            "request_id=%s status=%d",
            request.state.trace,
            response.status_code,
        )
        return response

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(router)
    app.include_router(gateway_routes)
    app.include_router(dashboard_routes)
    app.include_router(practice_routes)
    app.include_router(recovery_routes)
    app.include_router(graph_routes)
    app.include_router(memory_routes)
    app.include_router(learning_routes)
    app.include_router(quiz_routes)
    app.include_router(catalog_routes)
    app.include_router(document_routes)
    app.include_router(insight_routes)
    app.include_router(planner_routes)
    app.include_router(reader_routes)
    app.include_router(study_routes)
    app.include_router(tutor_routes)
    app.include_router(voice_routes)
    return app


app = create_app()
