.PHONY: install lint format test build

install:
	uv sync --all-extras --dev

lint:
	uv run ruff check .

format:
	uv run ruff format .

test:
	uv run python tests_manage.py test

build:
	uv build
