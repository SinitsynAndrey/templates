FROM python:3.14-slim-bookworm AS base

FROM base AS builder
COPY --from=ghcr.io/astral-sh/uv:0.12.3 /uv /bin/uv
ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_DOWNLOADS=never
WORKDIR /build
COPY README.md pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-cache

FROM base AS runtime
WORKDIR /srv
ENV PATH="/opt/venv/bin:${PATH}" \
    PYTHONPATH=/srv/app \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    GRANIAN_HOST=0.0.0.0 \
    GRANIAN_PORT=8000 \
    GRANIAN_INTERFACE=asgi
COPY --from=builder /opt/venv /opt/venv
COPY app/ /srv/app/
USER 10001:10001
EXPOSE 8000
CMD ["granian", "main:app"]
