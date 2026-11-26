from fastapi import FastAPI

from infrastructure.config import settings
from infrastructure.http.routers.health import router as health_router
from lifespan import lifespan


app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.include_router(health_router)
