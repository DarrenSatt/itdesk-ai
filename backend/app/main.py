import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1 import tickets, workspaces
from app.api.v1.router import router
from app.core.config import Settings, get_settings
from app.core.logging import configure_logging
from app.db.connection import make_engine


def create_app(settings: Settings | None = None) -> FastAPI:
    config = settings or get_settings()
    configure_logging()

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        application.state.engine = make_engine(config.database_url)
        logging.getLogger("itdesk").info("application_started")
        try:
            yield
        finally:
            if application.state.engine is not None:
                await application.state.engine.dispose()

    application = FastAPI(title="ITDesk AI", version=config.app_version, lifespan=lifespan)
    application.state.settings = config
    application.add_middleware(
        CORSMiddleware,
        allow_origins=config.frontend_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "PATCH"],
        allow_headers=["Accept", "Content-Type", "Authorization", "If-Match", "Idempotency-Key"],
    )

    @application.exception_handler(Exception)
    async def unexpected_error(request: Request, exc: Exception) -> JSONResponse:
        logging.getLogger("itdesk").error("unhandled_request_error")
        return JSONResponse({"detail": "Internal server error"}, status_code=500)

    application.include_router(router)
    application.include_router(workspaces.router)
    application.include_router(tickets.router)
    return application


app = create_app()
