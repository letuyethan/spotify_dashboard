"""Data extraction from the Spotify Web API."""

import pandas as pd
import spotipy


def fetch_recently_played(sp: spotipy.Spotify) -> pd.DataFrame:
    """Fetch the last 50 recently played tracks.

    This endpoint works with free Spotify accounts.
    Returns a DataFrame with one row per listening event.
    """
    results = sp.current_user_recently_played(limit=50)
    plays = results["items"]

    rows = []
    for item in plays:
        track = item["track"]
        artists = track["artists"]
        rows.append({
            "played_at": item["played_at"],
            "track_name": track["name"],
            "artist_name": artists[0]["name"] if artists else None,
            "album_name": track["album"]["name"],
            "track_uri": track["uri"],
            "artist_id": artists[0]["id"] if artists else None,
            "duration_ms": track["duration_ms"],
        })

    df = pd.DataFrame(rows)
    df["played_at"] = pd.to_datetime(df["played_at"])
    print(f"  Fetched {len(df)} recently played tracks.")
    return df
