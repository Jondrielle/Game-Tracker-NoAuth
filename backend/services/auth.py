import time

import httpx
from config import client_id, client_secret

cached_token = None
expires_at = 0


def get_access_token():

    url = "https://id.twitch.tv/oauth2/token"

    data = {
        "client_id": client_id,
        "client_secret": client_secret,
        "grant_type": "client_credentials",
    }

    response = httpx.post(url, data=data)
    response.raise_for_status()

    token_data = response.json()

    return token_data["access_token"], token_data["expires_in"]


def get_valid_token():
    global cached_token, expires_at

    if cached_token is None or time.time() >= expires_at:
        cached_token, expires_in = get_access_token()
        expires_at = time.time() + expires_in

    return cached_token
