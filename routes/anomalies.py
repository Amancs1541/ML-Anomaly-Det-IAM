from fastapi import APIRouter
import pandas as pd

router = APIRouter()

@router.get("/anomalies")
def anomalies():

    df = pd.read_csv("outputs/anomalies.csv")

    return df.head(100).to_dict(orient="records")