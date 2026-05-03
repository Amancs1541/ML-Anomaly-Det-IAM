from fastapi import APIRouter, UploadFile, File
import pandas as pd

from services import parser, validator, mapper, transformer, features, models
from services.evaluation import run_full_evaluation

from db.database import create_dataset, get_datasets

router = APIRouter()


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        df = parser.parse_file(file)

        if df is None or df.empty:
            return {"status": "error", "message": "File is empty"}

        valid, missing = validator.validate_schema(df)
        if not valid:
            return {
                "status": "error",
                "message": "Dataset not sufficient",
                "missing": missing
            }

        df = mapper.auto_map(df)
        df = transformer.transform(df)

        df = features.generate_features(df)
        df = models.run_all_models(df)

        preds = {
            "IsolationForest": df["iso"].apply(lambda x: 1 if x == -1 else 0),
            "OneClassSVM": df["svm"].apply(lambda x: 1 if x == -1 else 0),
            "LOF": df["lof"].apply(lambda x: 1 if x == -1 else 0),
            "Autoencoder": df["ae"]
        }

        y_true = preds["IsolationForest"]

        metrics_df = run_full_evaluation(
            y_true=y_true,
            preds_dict=preds,
            timestamps=df["timestamp"]
        )

        metrics = metrics_df.to_dict()

        # TIME SERIES
        ts_df = df.copy()
        ts_df["timestamp"] = pd.to_datetime(ts_df["timestamp"])

        time_series = (
            ts_df.set_index("timestamp")
            .resample("h")["anomaly"]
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

        # 🔥 SAVE DATASET
        dataset_id = create_dataset(metrics, time_series_data)

        return {
            "status": "success",
            "dataset_id": dataset_id
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"status": "error", "message": str(e)}


@router.get("/datasets")
def fetch_datasets():
    return get_datasets()