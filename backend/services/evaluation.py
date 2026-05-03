import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =============================
# TASK 1: METRICS
# =============================

def compute_metrics(y_true, y_pred):
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0)
    }


def evaluate_models(y_true, preds_dict):
    results = {}

    for model, preds in preds_dict.items():
        results[model] = compute_metrics(y_true, preds)

    df = pd.DataFrame(results).T
    df.to_csv(f"{OUTPUT_DIR}/metrics.csv")

    return df


# =============================
# TASK 2: VISUALIZATIONS
# =============================

def plot_model_comparison(metrics_df):
    plt.figure()
    metrics_df['f1'].plot(kind='bar')
    plt.title("Model Comparison (F1 Score)")
    plt.xlabel("Models")
    plt.ylabel("F1 Score")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/model_comparison.png")
    plt.close()


def plot_precision_recall(metrics_df):
    x = np.arange(len(metrics_df))
    width = 0.35

    plt.figure()
    plt.bar(x - width/2, metrics_df['precision'], width)
    plt.bar(x + width/2, metrics_df['recall'], width)

    plt.xticks(x, metrics_df.index)
    plt.title("Precision vs Recall")
    plt.xlabel("Models")
    plt.ylabel("Score")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/precision_recall.png")
    plt.close()


def plot_confusion_matrices(y_true, preds_dict):
    for model, preds in preds_dict.items():
        cm = confusion_matrix(y_true, preds)

        plt.figure()
        plt.imshow(cm)
        plt.title(f"Confusion Matrix - {model}")
        plt.xlabel("Predicted")
        plt.ylabel("Actual")

        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                plt.text(j, i, cm[i, j], ha="center", va="center")

        plt.tight_layout()
        plt.savefig(f"{OUTPUT_DIR}/confusion_matrix_{model}.png")
        plt.close()


def plot_anomaly_distribution(y_true):
    unique, counts = np.unique(y_true, return_counts=True)

    plt.figure()
    plt.pie(counts, labels=["Normal", "Anomaly"], autopct="%1.1f%%")
    plt.title("Anomaly Distribution")
    plt.savefig(f"{OUTPUT_DIR}/anomaly_distribution.png")
    plt.close()


def plot_time_series(timestamps, y_pred):
    df = pd.DataFrame({
        "timestamp": timestamps,
        "anomaly": y_pred
    })

    df = df.sort_values("timestamp")
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    df.set_index("timestamp", inplace=True)
    resampled = df.resample("h").sum()

    plt.figure()
    resampled['anomaly'].plot()
    plt.title("Time-Based Anomaly Detection")
    plt.xlabel("Time")
    plt.ylabel("Anomaly Count")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/time_series_anomalies.png")
    plt.close()


# =============================
# MASTER FUNCTION
# =============================

def run_full_evaluation(y_true, preds_dict, timestamps=None):
    metrics_df = evaluate_models(y_true, preds_dict)

    plot_model_comparison(metrics_df)
    plot_precision_recall(metrics_df)
    plot_confusion_matrices(y_true, preds_dict)
    plot_anomaly_distribution(y_true)

    if timestamps is not None:
        # use best model (example: Isolation Forest)
        plot_time_series(timestamps, preds_dict["IsolationForest"])

    return metrics_df