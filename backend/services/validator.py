REQUIRED_FIELDS = [
    ["user_id", "email", "username"],
    ["timestamp"],
    ["action", "event"],
    ["status"]
]

def validate_schema(df):
    cols = df.columns.str.lower()
    missing = []

    for group in REQUIRED_FIELDS:
        if not any(field in cols for field in group):
            missing.append(group)

    return len(missing) == 0, missing