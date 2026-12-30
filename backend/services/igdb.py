import httpx
from config import client_id
from services.auth import get_valid_token


def get_games():
    access_token = get_valid_token()

    url = "https://api.igdb.com/v4/games"

    headers = {"Client-ID": client_id, "Authorization": f"Bearer {access_token}"}

    query = """
        fields name,cover.url,summary,
        first_release_date,genres.name,platforms.name;
        limit 10;
    """

    response = httpx.post(url, headers=headers, content=query)
    response.raise_for_status()

    return response.json()
