import pandas as pd
import joblib

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import MinMaxScaler

logon = pd.read_csv("datasets/logon.csv")

logon.columns = [c.lower() for c in logon.columns]

logon = logon.rename(columns={
    "user": "user_id",
    "date": "timestamp",
    "pc": "device_name"
})

logon["timestamp"] = pd.to_datetime(
    logon["timestamp"]
)

logon["login_hour"] = (
    logon["timestamp"]
    .dt.hour
)

logon["login_frequency"] = (
    logon.groupby("user_id")
    ["user_id"]
    .transform("count")
)

features = logon[[
    "login_hour",
    "login_frequency"
]]

scaler = MinMaxScaler()

X = scaler.fit_transform(features)

model = IsolationForest(
    contamination=0.05,
    random_state=42
)

model.fit(X)

joblib.dump(
    model,
    "models/isolation_forest.pkl"
)

print("Model saved")