"""Configuration: loads credentials from .env and defines output paths."""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Spotify API credentials
CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI", "http://localhost:8888/callback")
SCOPES = "user-read-recently-played"

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
OUTPUT_DIR = PROJECT_ROOT / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

LISTEN_CSV = OUTPUT_DIR / "listen_data.csv"
MASTER_CSV = OUTPUT_DIR / "master_data.csv"
