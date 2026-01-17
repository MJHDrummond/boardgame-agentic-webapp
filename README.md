# boardgame-agentic-webapp

A minimal FastAPI skeleton for storing board games in a PostgreSQL database with a simple Jinja2 web UI.

This project was created by MJHDrummond with assistance from GitHub Copilot.

Quickstart
1. Copy `.env.example` to `.env` and adjust DATABASE_URL if needed.
2. Start a local Postgres for development (docker-compose provided):
   - docker-compose up -d
3. Install dependencies using uv (https://github.com/astral-sh/uv):
   - uv install
4. Initialize database and run the initial alembic migration (the repo includes an initial migration):
   - uv run alembic upgrade head
5. Seed example data (optional):
   - make seed
6. Run the app:
   - make run
7. Open http://127.0.0.1:8000

Notes
- This repo uses uv for dependency management and a pyproject.toml. If you prefer pip, you can also install packages from requirements.txt (not included by default).
- The project includes Alembic scaffolding and an initial migration to create the boardgame table.
