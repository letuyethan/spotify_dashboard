"""Spotify Recently Played -- Data Pipeline.

Fetches your last 50 recently played tracks from the Spotify API,
adds derived time columns, and exports an analysis-ready CSV for Tableau.

Usage:
    python -m src.main
"""

from src.auth import get_spotify_client
from src.extract import fetch_recently_played
from src.transform import build_master_table
from src.config import LISTEN_CSV, MASTER_CSV


def main():
    print("=" * 60)
    print("Spotify Recently Played -- Data Pipeline")
    print("=" * 60)

    # 1. Authenticate
    print("\n[1/3] Authenticating with Spotify...")
    sp = get_spotify_client()

    # 2. Fetch recently played
    print("\n[2/3] Fetching recently played tracks...")
    listen_df = fetch_recently_played(sp)
    listen_df.to_csv(LISTEN_CSV, index=False)

    # 3. Transform and export
    print("\n[3/3] Building master table...")
    master_df = build_master_table(listen_df)
    master_df.to_csv(MASTER_CSV, index=False)

    # Summary
    print(f"\n  Unique tracks:  {master_df['track_name'].nunique()}")
    print(f"  Unique artists: {master_df['artist_name'].nunique()}")
    print(f"  Date range:     {master_df['played_date'].min()} to {master_df['played_date'].max()}")
    print(f"  Total minutes:  {master_df['minutes_played'].sum():.1f}")

    print("\n" + "=" * 60)
    print("Done! Output files:")
    print(f"  {LISTEN_CSV}")
    print(f"  {MASTER_CSV}")
    print("=" * 60)


if __name__ == "__main__":
    main()
