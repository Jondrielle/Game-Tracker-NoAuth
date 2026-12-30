from fastapi import APIRouter
from services.igdb import get_games

igdb_router = APIRouter()


@igdb_router.get("/igdb/games")
def retrieve_games():
    return get_games()
