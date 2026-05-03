import pandas as pd
import io

def parse_file(file):
    content = file.file.read()

    if file.filename.endswith(".csv"):
        return pd.read_csv(io.BytesIO(content))

    elif file.filename.endswith(".json"):
        return pd.read_json(io.BytesIO(content))

    else:
        raise ValueError("Unsupported file format")