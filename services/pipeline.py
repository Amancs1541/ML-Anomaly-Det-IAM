from services.parser import load_datasets
from services.transformer import transform_logon
from services.features import generate_features
from services.models import train_models
from services.evaluation import create_metrics
from services.visualization import generate_all_graphs
from services.storage import save_anomalies

from sklearn.preprocessing import MinMaxScaler


def run_pipeline():

    print("Starting pipeline...")

    # =========================================
    # LOAD DATASETS
    # =========================================

    logon, device, file_df = load_datasets()

    # =========================================
    # TRANSFORM
    # =========================================

    print("Transforming datasets...")

    logon = transform_logon(logon)

    # =========================================
    # FEATURES
    # =========================================

    print("Generating features...")

    features, logon = generate_features(
        logon,
        device,
        file_df
    )

    print("Features generated")

    # =========================================
    # NORMALIZATION
    # =========================================

    print("Scaling features...")

    scaler = MinMaxScaler()

    X = scaler.fit_transform(features)

    print("Scaling completed")

    # =========================================
    # MODELS
    # =========================================

    iforest, lof = train_models(X)

    print("Running Isolation Forest...")

    logon["iforest"] = iforest.fit_predict(X)

    print("Isolation Forest completed")

    print("Running LOF...")

    logon["lof"] = lof.fit_predict(X)

    print("LOF completed")

    # =========================================
    # AUTOENCODER PLACEHOLDER
    # =========================================

    logon["autoencoder"] = logon["iforest"]

    # =========================================
    # FINAL ANOMALY FLAG
    # =========================================

    print("Generating anomaly labels...")

    logon["anomaly"] = (
        (logon["iforest"] == -1) |
        (logon["lof"] == -1)
    ).astype(int)

    # =========================================
    # SAVE ANOMALIES
    # =========================================

    print("Saving anomalies...")

    save_anomalies(logon)

    print("Anomalies saved")

    # =========================================
    # METRICS
    # =========================================

    print("Generating metrics...")

    metrics = create_metrics()

    print("Metrics generated")

    # =========================================
    # VISUALIZATION
    # =========================================

    print("Generating graphs...")

    generate_all_graphs(
        logon,
        metrics
    )

    print("Graphs generated")

    # =========================================
    # FINAL RESPONSE
    # =========================================

    return {
        "status": "completed",
        "rows_processed": len(logon),
        "anomalies_detected": int(
            logon["anomaly"].sum()
        ),
        "outputs_generated": [
            "anomaly_distribution.png",
            "confusion_matrix_IsolationForest.png",
            "confusion_matrix_LOF.png",
            "confusion_matrix_Autoencoder.png",
            "metrics.csv",
            "model_comparison.png",
            "precision_recall.png",
            "time_series_anomalies.png",
            "anomalies.csv"
        ]
    }