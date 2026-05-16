import os


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "outputs"
)

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)


def save_anomalies(df):

    anomalies = df[df["anomaly"] == 1]

    anomalies.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "anomalies.csv"
        ),
        index=False
    )

    print("Anomalies CSV saved")