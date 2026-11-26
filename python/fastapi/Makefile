.PHONY: run lint format test

run:
	PYTHONPATH=app uv run --locked granian --interface asgi main:app

lint:
	uv run --locked ruff check
	uv run --locked ruff format --check
	uv run --locked mypy

format:
	uv run --locked ruff check --fix
	uv run --locked ruff format

test:
	uv run --locked pytest
