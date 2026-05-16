import pandas as pd

def transform_logon(df):

    df.columns = [c.lower() for c in df.columns]

    df = df.rename(columns={
        "user": "user_id",
        "date": "timestamp",
        "pc": "device_name"
    })

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    df["login_hour"] = df["timestamp"].dt.hour

    df["login_day"] = df["timestamp"].dt.day_name()

    return df