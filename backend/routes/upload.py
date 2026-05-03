from fastapi import APIRouter, UploadFile, File
import pandas as pd

# Services
from services import parser, validator, mapper, transformer, features, models
from services.evaluation import run_full_evaluation

# DB
from db.database import create_dataset, get_datasets

router = APIRouter()


# ============================
# POST: Upload Dataset
# ============================
@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        # ----------------------------
        # 1. Parse File
        # ----------------------------
        df = parser.parse_file(file)

        if df is None or df.empty:
            return {
                "status": "error",
                "message": "File is empty or invalid"
            }

        # ----------------------------
        # 2. Validate Schema
        # ----------------------------
        valid, missing = validator.validate_schema(df)

        if not valid:
            return {
                "status": "error",
                "message": "Dataset not sufficient for IAM anomaly detection",
                "missing_fields": missing
            }

        # ----------------------------
        # 3. Auto Mapping
        # ----------------------------
        df = mapper.auto_map(df)

        # ----------------------------
        # 4. Transform
        # ----------------------------
        df = transformer.transform(df)

        if df.empty:
            return {
                "status": "error",
                "message": "No valid records after transformation"
            }

        # ----------------------------
        # 5. Feature Engineering
        # ----------------------------
        df = features.generate_features(df)

        # ----------------------------
        # 6. Run Models
        # ----------------------------
        df = models.run_all_models(df)

        # ----------------------------
        # 7. Prepare Predictions
        # ----------------------------
        preds = {
            "IsolationForest": df["iso"].apply(lambda x: 1 if x == -1 else 0),
            "OneClassSVM": df["svm"].apply(lambda x: 1 if x == -1 else 0),
            "LOF": df["lof"].apply(lambda x: 1 if x == -1 else 0),
            "Autoencoder": df["ae"]
        }

        # ----------------------------
        # 8. True Labels (if available)
        # ----------------------------
        if "label" in df.columns:
            y_true = df["label"]
        else:
            # fallback (unsupervised)
            y_true = preds["IsolationForest"]

        # ----------------------------
        # 9. Evaluation + Graphs
        # ----------------------------
        metrics_df = run_full_evaluation(
            y_true=y_true,
            preds_dict=preds,
            timestamps=df["timestamp"]
        )

        metrics = metrics_df.to_dict()

        # ----------------------------
        # 10. Time Series Data
        # ----------------------------
        ts_df = df.copy()
        ts_df["timestamp"] = pd.to_datetime(ts_df["timestamp"])
        ts_df = ts_df.sort_values("timestamp")

        time_series = (
            ts_df
            .set_index("timestamp")
            .resample("H")["anomaly"]
            .sum()
            .reset_index()
        )

        time_series_data = [
            {
                "time": str(row["timestamp"]),
                "anomalies": int(row["anomaly"])
            }
            for _, row in time_series.iterrows()
        ]

        # ----------------------------
        # 11. Save Dataset in DB
        # ----------------------------
        dataset_id = create_dataset(metrics, time_series_data)

        # ----------------------------
        # 12. Final Response
        # ----------------------------
        return {
            "status": "success",
            "dataset_id": dataset_id,
            "total_records": len(df),
            "anomalies": int(df["anomaly"].sum()),
            "message": "Dataset processed successfully"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


# ============================
# GET: Fetch All Datasets
# ============================
@router.get("/datasets")
def fetch_datasets():
    return get_datasets()