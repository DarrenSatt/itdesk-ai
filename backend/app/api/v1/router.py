import logging

from fastapi import APIRouter, Request
from pydantic import BaseModel
from sqlalchemy.exc import SQLAlchemyError
from starlette.responses import JSONResponse

from app.db.connection import check_database

router = APIRouter(prefix="/api/v1")


class Health(BaseModel):
    status: str = "ok"
    service: str = "itdesk-ai-backend"
    version: str


@router.get("/health", response_model=Health)
async def health(request: Request) -> Health:
    return Health(version=request.app.state.settings.app_version)


@router.get("/ready")
async def ready(request: Request) -> JSONResponse:
    engine = request.app.state.engine
    if engine is None:
        return JSONResponse({"status": "not_ready", "database": "not_configured"}, 503)
    try:
        if await check_database(engine):
            return JSONResponse({"status": "ready", "database": "connected"})
    except (SQLAlchemyError, OSError):
        logging.getLogger("itdesk").warning("database_unavailable")
    return JSONResponse({"status": "not_ready", "database": "unavailable"}, 503)
