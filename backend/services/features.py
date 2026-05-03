def generate_features(df):
    df = df.sort_values(by="timestamp")

    df['login_count'] = df.groupby('user_id').cumcount()

    df['failed_login'] = df['status'].apply(lambda x: 1 if "fail" in x else 0)
    df['failed_count'] = df.groupby('user_id')['failed_login'].cumsum()

    df['hour'] = df['timestamp'].dt.hour

    df['unusual_time'] = df['hour'].apply(
        lambda x: 1 if x < 5 or x > 23 else 0
    )

    return df