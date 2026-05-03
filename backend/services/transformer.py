import pandas as pd
import uuid

def transform(df):
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    df['record_id'] = [str(uuid.uuid4()) for _ in range(len(df))]
    df['status'] = df['status'].astype(str).str.lower()

    return df.dropna(subset=['timestamp'])