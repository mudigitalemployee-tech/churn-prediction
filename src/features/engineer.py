"""
Phase 6 — Feature Engineering
Builds model-ready features from cleaned data.
"""
import pandas as pd


def engineer_features(df: pd.DataFrame, target_col: str = "Churn") -> tuple:
    """Return X (features) and y (target)."""
    y = df[target_col]
    X = df.drop(columns=[target_col])
    X = pd.get_dummies(X, drop_first=True)
    print(f"[Features] {X.shape[1]} features prepared.")
    return X, y
