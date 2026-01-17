from typing import List, Optional
from sqlmodel import Session, select

from .models import BoardGame

def create_boardgame(session: Session, *, title: str, **kwargs) -> BoardGame:
    game = BoardGame(title=title, **kwargs)
    session.add(game)
    session.commit()
    session.refresh(game)
    return game

def get_boardgame(session: Session, game_id: int) -> Optional[BoardGame]:
    return session.get(BoardGame, game_id)


def list_boardgames(session: Session) -> List[BoardGame]:
    statement = select(BoardGame).order_by(BoardGame.title)
    return session.exec(statement).all()
