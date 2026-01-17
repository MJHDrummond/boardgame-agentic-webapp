.PHONY: run seed test

run:
	uv run uvicorn boardgames.main:app --reload --host ${HOST} --port ${PORT}

seed:
	uv run python scripts/seed_data.py

test:
	uv run pytest -q
