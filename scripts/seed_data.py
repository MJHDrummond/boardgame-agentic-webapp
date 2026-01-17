"""
Seed script to create example board games.
Run with:
    uv run python scripts/seed_data.py
"""
from sqlmodel import Session, select
from boardgames.db import engine, init_db
from boardgames.models import BoardGame

EXAMPLES = [
    {
        "title": "Catan",
        "min_players": 3,
        "max_players": 4,
        "play_time_minutes": 90,
        "year": 1995,
        "description": "Trade, build and settle the island of Catan."
    },
    {
        "title": "Pandemic",
        "min_players": 2,
        "max_players": 4,
        "play_time_minutes": 60,
        "year": 2008,
        "description": "Cooperative game to stop outbreaks around the world."
    },
]

def seed():
    init_db()
    with Session(engine) as session:
        for ex in EXAMPLES:
            exists = session.exec(select(BoardGame).where(BoardGame.title == ex["title"])).first()
            if exists:
                print(f"Skipping existing: {ex['title']}")
                continue
            g = BoardGame(**ex)
            session.add(g)
        session.commit()
    print("Seeding done.")


if __name__ == "__main__":
    seed()
