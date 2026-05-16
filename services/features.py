import numpy as np

def generate_features(logon, device, file_df):

    logon["login_frequency"] = (
        logon.groupby("user_id")
        ["user_id"]
        .transform("count")
    )

    logon["night_login"] = np.where(
        (logon["login_hour"] < 6) |
        (logon["login_hour"] > 22),
        1,
        0
    )

    logon["weekend_login"] = np.where(
        logon["login_day"].isin([
            "Saturday",
            "Sunday"
        ]),
        1,
        0
    )

    logon["pc_switch_count"] = (
        logon.groupby("user_id")
        ["device_name"]
        .transform("nunique")
    )

    features = logon[[
        "login_hour",
        "login_frequency",
        "night_login",
        "weekend_login",
        "pc_switch_count"
    ]]

    return features, logon