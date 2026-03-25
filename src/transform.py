"""Data transformation: clean, enrich, and export."""

import pandas as pd


def build_master_table(listen_df: pd.DataFrame) -> pd.DataFrame:
    """Build an analysis-ready master table from raw listening data.

    Adds derived columns useful for Tableau:
    - played_date, played_hour, day_of_week (time dimensions)
    - minutes_played (human-readable duration)
    - listen_count (how many times each track was played)
    """
    df = listen_df.copy()

    # Time dimensions
    df["played_date"] = df["played_at"].dt.date
    df["played_hour"] = df["played_at"].dt.hour
    df["day_of_week"] = df["played_at"].dt.day_name()
    df["minutes_played"] = df["duration_ms"] / 60_000

    # Listen count per track
    counts = df.groupby("track_uri").size().reset_index(name="listen_count")
    df = df.merge(counts, on="track_uri", how="left")

    print(f"  Master table: {df.shape[0]} rows, {df.shape[1]} columns.")
    return df
