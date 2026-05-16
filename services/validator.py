REQUIRED_COLUMNS = [
    "user",
    "pc",
    "date"
]


def validate_dataset(df):

    columns = [c.lower() for c in df.columns]

    missing = []

    for col in REQUIRED_COLUMNS:
        if col not in columns:
            missing.append(col)

    if missing:
        raise Exception(
            f"Missing columns: {missing}"
        )