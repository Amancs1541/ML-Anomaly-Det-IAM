from fastapi import APIRouter
import pandas as pd

router = APIRouter()

@router.get("/metrics")
def metrics():

    df = pd.read_csv("outputs/metrics.csv")

    return df.to_dict(orient="records")