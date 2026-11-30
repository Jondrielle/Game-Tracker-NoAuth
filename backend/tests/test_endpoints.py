import os
from datetime import date

import pytest
from database import get_session
from dotenv import load_dotenv
from enums.game_enums import Genre, Platform, Status
from fastapi.testclient import TestClient
from main import app
from models.game import Game
from sqlalchemy import delete
from sqlalchemy.engine import make_url
from sqlmodel import Session, SQLModel, create_engine

load_dotenv()

test_db_url = os.getenv("TEST_DATABASE_URL")
dev_db_url = os.getenv("DATABASE_URL")

if not test_db_url:
    raise RuntimeError("TEST_DATABASE_URL is not configured")

if test_db_url == dev_db_url:
    raise RuntimeError("Test database cannot be the same as development database")

if make_url(test_db_url).database != "game_tracker_test":
    raise RuntimeError("Tests must use game_tracker_test")


test_engine = create_engine(test_db_url)


def get_test_session():
    with Session(test_engine) as session:
        yield session


client = TestClient(app)


@pytest.fixture(scope="module", autouse=True)
def setup_test_database():
    SQLModel.metadata.create_all(test_engine)

    app.dependency_overrides[get_session] = get_test_session

    yield

    app.dependency_overrides.pop(get_session, None)


@pytest.fixture(scope="function", autouse=True)
def clean_database():
    with Session(test_engine) as session:
        session.exec(delete(Game))
        session.commit()


@pytest.fixture()
def game_data():
    return Game(
        name="Minecraft",
        synopsis="About a guy named Steve",
        status=Status.PLAYING,
        rating=2,
        notes="Can not wait for the second game",
        platform=Platform.PC,
        genres=[Genre.ACTION, Genre.ADVENTURE],
        release_date=date(2011, 11, 19),
    )


def test_database_override():
    assert app.dependency_overrides[get_session] == get_test_session


def test_create_game(game_data):
    response = client.post("/game", json=game_data.model_dump(mode="json"))

    assert response.status_code == 200

    data = response.json()

    assert data["id"] is not None
    assert data["name"] == game_data.name
    assert data["rating"] == game_data.rating
    assert data["synopsis"] == game_data.synopsis
    assert data["notes"] == game_data.notes
    assert data["status"] == game_data.status.value
    assert data["platform"] == game_data.platform.value
    assert data["genres"] == game_data.genres
    assert data["release_date"] == game_data.release_date.isoformat()


def test_create_game_missing_fields():
    response = client.post("/game", json={"game": "name"})

    assert response.status_code == 422


def test_retrieve_all_gadmes_empty():
    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data == []


def test_retrieve_all_games(game_data):
    client.post("/game", json=game_data.model_dump(mode="json"))

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == game_data.name


def test_retrieve_a_game_by_id(game_data):
    response = client.post("/game", json=game_data.model_dump(mode="json"))

    data = response.json()

    game_id = data["id"]

    get_response = client.get(f"/{game_id}")

    assert get_response.status_code == 200

    retrieved_data = get_response.json()

    assert retrieved_data["id"] == game_id
    assert retrieved_data["name"] == game_data.name


def test_retrieve_nonexistent_game():
    response = client.get(f"/{3}")

    assert response.status_code == 404


def test_delete_an_existing_game(game_data):
    response = client.post("/game", json=game_data.model_dump(mode="json"))

    assert response.status_code == 200

    game = response.json()

    game_id = game["id"]

    delete_response = client.delete(f"/game/{game_id}")

    assert delete_response.status_code == 200

    get_response = client.get(f"/{game_id}")

    assert get_response.status_code == 404


def test_delete_a_nonexistent_game():
    response = client.delete(f"/game/{90}")

    assert response.status_code == 404


def test_delete_all_games(game_data):
    response = client.post("/game", json=game_data.model_dump(mode="json"))

    assert response.status_code == 200

    delete_response = client.delete("/games")

    assert delete_response.status_code == 200


def test_delete_all_games_empty():
    response = client.delete("/games")

    assert response.status_code == 200

    get_response = client.get("/")

    assert get_response.json() == []


def test_update_a_single_field(game_data):
    response = client.post("/game", json=game_data.model_dump(mode="json"))

    assert response.status_code == 200

    original_data = response.json()

    game_id = original_data["id"]

    update_response = client.patch(f"/game/{game_id}", json={"name": "Sims2"})

    assert update_response.status_code == 200

    updated_data = update_response.json()

    assert updated_data["name"] == "Sims2"


def test_update_multiple_fields(game_data):
    response = client.post("/game", json=game_data.model_dump(mode="json"))

    assert response.status_code == 200

    original_data = response.json()

    game_id = original_data["id"]

    update_response = client.patch(
        f"/game/{game_id}",
        json={
            "name": "Sims2",
            "rating": 5,
            "notes": "Really enjoyed this game",
        },
    )

    assert update_response.status_code == 200

    updated_data = update_response.json()

    assert updated_data["name"] == "Sims2"
    assert updated_data["rating"] == 5
    assert updated_data["notes"] == "Really enjoyed this game"


def test_verify_omitted_fields_remain_unchanged(game_data):
    response = client.post("/game", json=game_data.model_dump(mode="json"))

    assert response.status_code == 200

    original_data = response.json()

    game_id = original_data["id"]

    update_response = client.patch(f"/game/{game_id}", json={"name": "Sims2"})

    assert update_response.status_code == 200

    updated_data = update_response.json()

    assert updated_data["name"] == "Sims2"
    assert updated_data["rating"] == original_data["rating"]
    assert updated_data["synopsis"] == original_data["synopsis"]
    assert updated_data["notes"] == original_data["notes"]
    assert updated_data["status"] == original_data["status"]
    assert updated_data["platform"] == original_data["platform"]
    assert updated_data["genres"] == original_data["genres"]
    assert updated_data["release_date"] == original_data["release_date"]


def test_update_nonexistent_game(game_data):
    response = client.patch("/game/3", json=game_data.model_dump(mode="json"))

    assert response.status_code == 404
