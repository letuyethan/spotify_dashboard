"""Spotify OAuth 2.0 authentication."""

import spotipy
from spotipy.oauth2 import SpotifyOAuth
from src.config import CLIENT_ID, CLIENT_SECRET, REDIRECT_URI, SCOPES


def get_spotify_client() -> spotipy.Spotify:
    """Authenticate with Spotify using OAuth 2.0.

    On first run, a browser window opens for login.
    The token is cached in .cache for subsequent runs.
    """
    if not CLIENT_ID or not CLIENT_SECRET:
        raise ValueError(
            "Missing Spotify credentials. "
            "Copy .env.example to .env and fill in your client ID and secret."
        )

    auth_manager = SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=SCOPES,
    )
    return spotipy.Spotify(auth_manager=auth_manager, requests_timeout=10, retries=5)
