"""
Phase 6 — Data Cleaning
Handles nulls, type casting, and deduplication.
"""
import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw dataframe."""
    df = df.drop_duplicates()
    df = df.dropna(thresh=int(len(df.columns) * 0.5))
    print(f"[Cleaning] {len(df)} rows after cleaning.")
    return df
