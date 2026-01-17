from fastapi.testclient import TestClient
from boardgames.main import app
from boardgames.db import init_db, engine
from sqlmodel import Session, select
from boardgames.models import BoardGame

client = TestClient(app)

def setup_module(module):
    init_db()
    with Session(engine) as s:
        s.add(BoardGame(title="Test Game", min_players=1, max_players=4))
        s.commit()

def test_index():
    r = client.get("/")
    assert r.status_code == 200
    assert "Boardgames" in r.text
    assert "Test Game" in r.text

def test_detail():
    with Session(engine) as s:
        game = s.exec(select(BoardGame).where(BoardGame.title == "Test Game")).first()
        gid = game.id
    r = client.get(f"/games/{gid}")
    assert r.status_code == 200
    assert "Test Game" in r.text
