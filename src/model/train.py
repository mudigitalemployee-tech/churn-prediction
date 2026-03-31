"""
Phase 6 — Model Training
Trains Logistic Regression for churn prediction.
"""
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import pandas as pd


def train_model(X: pd.DataFrame, y: pd.Series) -> LogisticRegression:
    """Train and evaluate Logistic Regression model."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print("[Model] Classification Report:")
    print(classification_report(y_test, y_pred))
    return model
