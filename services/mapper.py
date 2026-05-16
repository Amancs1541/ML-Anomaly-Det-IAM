COLUMN_MAPPING = {
    "user": "user_id",
    "date": "timestamp",
    "pc": "device_name"
}


def auto_map_columns(df):

    df.columns = [c.lower() for c in df.columns]

    df = df.rename(columns=COLUMN_MAPPING)

    return df