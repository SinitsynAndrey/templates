from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import structlog

from fastapi import FastAPI

from infrastructure.logging import configure_logging


logger = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    configure_logging()
    logger.info("Application started", app_name=app.title)
    app.state.ready = True
    try:
        yield
    finally:
        app.state.ready = False
        logger.info("Application stopped", app_name=app.title)
