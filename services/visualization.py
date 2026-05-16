import os
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.metrics import confusion_matrix
from sklearn.metrics import ConfusionMatrixDisplay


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


def generate_all_graphs(df, metrics):

    # =========================================
    # ANOMALY DISTRIBUTION
    # =========================================

    plt.figure(figsize=(6, 6))

    df["anomaly"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.title("Anomaly Distribution")

    plt.savefig(
        os.path.join(
            OUTPUT_DIR,
            "anomaly_distribution.png"
        )
    )

    plt.close()

    # =========================================
    # MODEL COMPARISON
    # =========================================

    plt.figure(figsize=(8, 5))

    plt.bar(
        metrics["model"],
        metrics["f1_score"]
    )

    plt.title("Model Comparison")

    plt.ylabel("F1 Score")

    plt.savefig(
        os.path.join(
            OUTPUT_DIR,
            "model_comparison.png"
        )
    )

    plt.close()

    # =========================================
    # PRECISION RECALL GRAPH
    # =========================================

    plt.figure(figsize=(8, 5))

    plt.plot(
        metrics["model"],
        metrics["precision"],
        marker="o",
        label="Precision"
    )

    plt.plot(
        metrics["model"],
        metrics["recall"],
        marker="o",
        label="Recall"
    )

    plt.legend()

    plt.title("Precision vs Recall")

    plt.savefig(
        os.path.join(
            OUTPUT_DIR,
            "precision_recall.png"
        )
    )

    plt.close()

    # =========================================
    # TIME SERIES ANOMALIES
    # =========================================

    anomaly_times = (
        df[df["anomaly"] == 1]
        .groupby("login_hour")
        .size()
    )

    plt.figure(figsize=(10, 5))

    anomaly_times.plot(kind="line")

    plt.title("Time Series Anomalies")

    plt.xlabel("Hour")

    plt.ylabel("Anomaly Count")

    plt.savefig(
        os.path.join(
            OUTPUT_DIR,
            "time_series_anomalies.png"
        )
    )

    plt.close()

    # =========================================
    # CONFUSION MATRICES
    # =========================================

    models = [
        "iforest",
        "lof",
        "autoencoder"
    ]

    model_names = {
        "iforest": "IsolationForest",
        "lof": "LOF",
        "autoencoder": "Autoencoder"
    }

    for model in models:

        if model not in df.columns:
            continue

        y_true = df["anomaly"]

        y_pred = (
            df[model] == -1
        ).astype(int)

        cm = confusion_matrix(
            y_true,
            y_pred
        )

        disp = ConfusionMatrixDisplay(
            confusion_matrix=cm
        )

        disp.plot()

        plt.title(
            f"Confusion Matrix - {model_names[model]}"
        )

        plt.savefig(
            os.path.join(
                OUTPUT_DIR,
                f"confusion_matrix_{model_names[model]}.png"
            )
        )

        plt.close()

    print("All graphs saved successfully")