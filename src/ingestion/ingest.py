"""
Phase 6 — Data Ingestion
Loads raw churn dataset from CSV source.
"""
import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    """Load raw customer data from CSV."""
    df = pd.read_csv(path)
    print(f"[Ingestion] Loaded {len(df)} rows, {len(df.columns)} columns.")
    return df
