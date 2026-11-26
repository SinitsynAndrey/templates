from fastapi import APIRouter, Request, Response, status

from infrastructure.http.schemas.health import HealthSchema, ReadySchema


router = APIRouter(prefix="/v1", tags=["Health"])


@router.get("/health")
async def health() -> HealthSchema:
    return HealthSchema()


@router.get("/ready", responses={status.HTTP_503_SERVICE_UNAVAILABLE: {"model": ReadySchema}})
async def ready(request: Request, response: Response) -> ReadySchema:
    if getattr(request.app.state, "ready", False):
        return ReadySchema(status="ok")
    response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return ReadySchema(status="degraded")
