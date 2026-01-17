from typing import Optional
from sqlmodel import SQLModel, Field


class BoardGame(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    min_players: Optional[int] = None
    max_players: Optional[int] = None
    play_time_minutes: Optional[int] = None
    year: Optional[int] = None
    description: Optional[str] = None
