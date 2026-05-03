import pandas as pd


def auto_map(df: pd.DataFrame) -> pd.DataFrame:
    column_map = {}
    used_targets = set()

    for col in df.columns:
        c = col.lower()
        target = None

        # ----------------------------
        # USER
        # ----------------------------
        if any(x in c for x in ["user", "principal", "email", "name"]):
            target = "user_id"

        # ----------------------------
        # TIME
        # ----------------------------
        elif any(x in c for x in ["time", "date"]):
            target = "timestamp"

        # ----------------------------
        # IP
        # ----------------------------
        elif "ip" in c:
            target = "ip_address"

        # ----------------------------
        # ACTION
        # ----------------------------
        elif any(x in c for x in ["action", "event", "app", "operation"]):
            target = "action"

        # ----------------------------
        # APPLY ONLY IF NOT DUPLICATE
        # ----------------------------
        if target and target not in used_targets:
            column_map[col] = target
            used_targets.add(target)

    df = df.rename(columns=column_map)

    # 🔥 REMOVE DUPLICATE COLUMNS IF ANY STILL EXIST
    df = df.loc[:, ~df.columns.duplicated()]

    # ----------------------------
    # HANDLE STATUS
    # ----------------------------
    if "status" in df.columns:
        def extract_status(x):
            if isinstance(x, dict):
                return "success" if x.get("errorCode", 1) == 0 else "failure"
            return "unknown"

        df["status"] = df["status"].apply(extract_status)

    if "status" not in df.columns:
        df["status"] = "success"

    return df