import sqlite3
import uuid
import json
import os

# ✅ FIXED PATH (VERY IMPORTANT)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "iam.db")

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS datasets (
    id TEXT PRIMARY KEY,
    created_at TEXT,
    metrics TEXT,
    time_series TEXT
)
""")

conn.commit()


def create_dataset(metrics, time_series):
    dataset_id = str(uuid.uuid4())

    cursor.execute("""
    INSERT INTO datasets (id, created_at, metrics, time_series)
    VALUES (?, datetime('now'), ?, ?)
    """, (
        dataset_id,
        json.dumps(metrics),
        json.dumps(time_series)
    ))
    
    conn.commit()
    print("✅ Saved dataset:", dataset_id)   # DEBUG

    return dataset_id


def get_datasets():
    cursor.execute("SELECT * FROM datasets ORDER BY created_at DESC")
    rows = cursor.fetchall()

    data = []
    for r in rows:
        data.append({
            "id": r[0],
            "created_at": r[1],
            "metrics": json.loads(r[2]),
            "time_series": json.loads(r[3])
        })

    return data