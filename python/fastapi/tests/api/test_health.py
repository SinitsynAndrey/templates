from collections.abc import AsyncIterator

import pytest

from httpx import ASGITransport, AsyncClient

from main import app


@pytest.fixture
async def client() -> AsyncIterator[AsyncClient]:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://testserver") as client:
        yield client


async def test_health_does_not_require_startup(client: AsyncClient) -> None:
    response = await client.get("/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


async def test_readiness_follows_lifespan(client: AsyncClient) -> None:
    async with app.router.lifespan_context(app):
        response = await client.get("/v1/ready")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    response = await client.get("/v1/ready")
    assert response.status_code == 503
    assert response.json() == {"status": "degraded"}
