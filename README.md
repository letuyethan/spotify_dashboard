# Spotify Dashboard

A data pipeline that fetches your recent Spotify listening history and exports an analysis-ready CSV for Tableau visualization.

Inspired by [Noah Weinstock's Spotify Re-Wrapped](https://github.com/nrweinst/Spotify-Dashboard).

## Repository Structure

```
spotify-dashboard/
├── src/
│   ├── __init__.py       # Package marker
│   ├── config.py         # Loads credentials from .env, defines output paths
│   ├── auth.py           # Spotify OAuth 2.0 authentication
│   ├── extract.py        # Fetches recently played tracks from the API
│   ├── transform.py      # Adds derived columns, builds master table
│   └── main.py           # Entry point -- runs the full pipeline
├── output/               # Generated CSV files (gitignored)
├── .env.example          # Template for Spotify API credentials
├── .gitignore
├── requirements.txt
├── TABLEAU_GUIDE.md      # Step-by-step Tableau dashboard instructions
└── README.md
```

## How It Works

The pipeline runs in 3 steps:

1. **Authenticate** -- Opens a browser for Spotify OAuth login (first run only; token is cached)
2. **Fetch recently played** -- Gets your last 50 tracks via the Spotify API
3. **Transform and export** -- Adds derived time columns and exports a Tableau-ready CSV

### Output: `master_data.csv`

| Field | Description |
|---|---|
| `played_at` | Timestamp of when the track was played |
| `track_name` | Song title |
| `artist_name` | Primary artist |
| `album_name` | Album title |
| `track_uri` | Spotify URI (unique track identifier) |
| `duration_ms` | Track duration in milliseconds |
| `played_date` | Date only (for daily aggregation) |
| `played_hour` | Hour of day, 0-23 (for time-of-day analysis) |
| `day_of_week` | Monday, Tuesday, etc. |
| `minutes_played` | Duration in minutes |
| `listen_count` | How many times this track appears in the dataset |

## Setup

### 1. Create a Spotify App

1. Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Create a new app
3. Under **Redirect URIs**, add: `http://localhost:8888/callback`
4. Note your **Client ID** and **Client Secret**

### 2. Configure credentials

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
SPOTIFY_REDIRECT_URI=http://localhost:8888/callback
```

### 3. Install dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Run the pipeline

```bash
python -m src.main
```

On the first run, a browser window opens for Spotify authorization. After that, the token is cached and subsequent runs are automatic.

The output CSV appears in `output/master_data.csv`.

## Building the Tableau Dashboard

See [TABLEAU_GUIDE.md](TABLEAU_GUIDE.md) for detailed step-by-step instructions on building an interactive dashboard from the output data, including:

- Top Artists and Top Tracks charts
- Listening by Hour and Day of Week breakdowns
- Timeline visualization
- KPI summary cards
- Interactive filter actions

## Limitations

- The Spotify API returns only the **last 50 tracks** played
- Since November 2024, endpoints like `/audio-features`, `/tracks`, and `/artists` require the app owner to have a **Spotify Premium** subscription. This pipeline works with free accounts by using only the `/me/player/recently-played` endpoint

## Credits

- Pipeline inspired by [Noah Weinstock's Spotify Dashboard](https://github.com/nrweinst/Spotify-Dashboard)
- Built with [spotipy](https://github.com/spotipy-dev/spotipy) and [pandas](https://pandas.pydata.org/)
