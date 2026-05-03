def validate_schema(df):
    columns = [c.lower() for c in df.columns]

    missing = []

    # ----------------------------
    # USER FIELD CHECK
    # ----------------------------
    user_fields = ["user_id", "email", "username", "userprincipalname"]
    if not any(field in columns for field in user_fields):
        missing.append("user_id/email/username")

    # ----------------------------
    # TIMESTAMP CHECK
    # ----------------------------
    time_fields = ["timestamp", "createddatetime", "time", "date"]
    if not any(field in columns for field in time_fields):
        missing.append("timestamp")

    # ----------------------------
    # ACTION CHECK
    # ----------------------------
    action_fields = ["action", "event", "appdisplayname", "operation"]
    if not any(field in columns for field in action_fields):
        missing.append("action/event")

    # ----------------------------
    # STATUS CHECK (OPTIONAL BUT IMPORTANT)
    # ----------------------------
    status_fields = ["status", "result"]
    if not any(field in columns for field in status_fields):
        # Not blocking, but warn
        pass

    is_valid = len(missing) == 0

    return is_valid, missing