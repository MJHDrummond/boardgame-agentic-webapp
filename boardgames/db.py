import os
from typing import Generator

from sqlmodel import create_engine, SQLModel, Session

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://boardgame:boardgamepass@localhost:5432/db_boardgame_webapp")

# Postgres connect args are empty
engine = create_engine(DATABASE_URL, echo=False)

def init_db() -> None:
    """
    Create database tables.
    Call this at app startup.
    """
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    """
    FastAPI dependency that yields a SQLModel Session.
    """
    with Session(engine) as session:
        yield session
