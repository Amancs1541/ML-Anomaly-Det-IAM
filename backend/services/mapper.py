def auto_map(df):
    mapping = {}

    for col in df.columns:
        c = col.lower()

        if "user" in c or "email" in c:
            mapping[col] = "user_id"
        elif "time" in c:
            mapping[col] = "timestamp"
        elif "ip" in c:
            mapping[col] = "ip"
        elif "status" in c or "result" in c:
            mapping[col] = "status"
        elif "action" in c or "event" in c:
            mapping[col] = "action"

    return df.rename(columns=mapping)