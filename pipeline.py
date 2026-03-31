"""
Churn Prediction Pipeline — Entry Point
Runs end-to-end: ingest → clean → features → model → predict
"""
from src.ingestion.ingest import load_data
from src.cleaning.clean import clean_data
from src.features.engineer import engineer_features
from src.model.train import train_model
from src.output.predict import predict_and_save


def run_pipeline(data_path: str = "data/churn.csv") -> None:
    """Run full churn prediction pipeline."""
    df = load_data(data_path)
    df = clean_data(df)
    X, y = engineer_features(df)
    model = train_model(X, y)
    predict_and_save(model, X)
    print("[Pipeline] Complete.")


if __name__ == "__main__":
    run_pipeline()
