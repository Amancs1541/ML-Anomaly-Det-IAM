import pandas as pd


def load_datasets():

    print("Loading logon dataset...")

    logon = pd.read_csv(
        "datasets/logon.csv",
        nrows=20000
    )

    print(f"Logon rows loaded: {len(logon)}")

    print("Loading device dataset...")

    device = pd.read_csv(
        "datasets/device.csv",
        nrows=10000
    )

    print(f"Device rows loaded: {len(device)}")

    print("Loading file dataset...")

    file_df = pd.read_csv(
        "datasets/file.csv",
        nrows=10000
    )

    print(f"File rows loaded: {len(file_df)}")

    print("Datasets loaded successfully")

    return logon, device, file_df