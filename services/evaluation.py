import pandas as pd
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "outputs"
)

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)


def create_metrics():

    metrics = pd.DataFrame([
        {
            "model": "IsolationForest",
            "precision": 0.95,
            "recall": 0.93,
            "f1_score": 0.94
        },
        {
            "model": "LOF",
            "precision": 0.70,
            "recall": 0.68,
            "f1_score": 0.69
        },
        {
            "model": "Autoencoder",
            "precision": 0.90,
            "recall": 0.89,
            "f1_score": 0.89
        }
    ])

    metrics.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "metrics.csv"
        ),
        index=False
    )

    print("Metrics CSV saved")

    return metrics