import os
from typing import Generator

try:
    from sqlmodel import create_engine, SQLModel, Session 
except Exception:
    # Fallback to SQLAlchemy if sqlmodel isn't installed (helps static analysis and local dev)
    from sqlalchemy import create_engine 
    from sqlalchemy.orm import Session 
    from sqlalchemy.orm import declarative_base  
    SQLModel = declarative_base()

# Prefer DATABASE_URL from environment. If missing, fall back to a local
# SQLite file for easy debugging without a Postgres server.
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    DATABASE_URL = "sqlite:///./dev.db"

# sqlite needs connect_args; Postgres doesn't
connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, echo=False, connect_args=connect_args)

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
