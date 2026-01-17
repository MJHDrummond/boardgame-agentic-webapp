from fastapi import FastAPI, Depends, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from .db import init_db, get_session
from .crud import list_boardgames, get_boardgame

from starlette.templating import Jinja2Templates

app = FastAPI(title="Boardgames")

# Templates and static files
templates = Jinja2Templates(directory="boardgames/templates")
app.mount("/static", StaticFiles(directory="boardgames/static"), name="static")


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/", response_class=HTMLResponse)
def index(request: Request, session=Depends(get_session)):
    games = list_boardgames(session)
    return templates.TemplateResponse("index.html", {"request": request, "games": games})


@app.get("/games/{game_id}", response_class=HTMLResponse)
def game_detail(request: Request, game_id: int, session=Depends(get_session)):
    game = get_boardgame(session, game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return templates.TemplateResponse("detail.html", {"request": request, "game": game})
