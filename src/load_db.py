"""
load_db.py — Load Cleaned Data into SQLite

Takes the cleaned CSV and loads it into a SQLite database
so we can run SQL queries against it in the queries/ folder.

Why SQLite? It's serverless, zero-config, and perfect for
local data projects. The same SQL you write here translates
directly to PostgreSQL, BigQuery, Snowflake, etc.
"""

import sqlite3
import pandas as pd
from pathlib import Path

CLEAN_PATH = Path("data/cleaned/dataset_clean.csv")
DB_PATH = Path("data/database.db")
TABLE_NAME = "main_data"


def load_to_sqlite(csv_path: Path = CLEAN_PATH, db_path: Path = DB_PATH) -> None:
    """Load a cleaned CSV into a SQLite database table."""
    print("=" * 50)
    print("LOADING TO SQLITE")
    print("=" * 50)

    # Read cleaned data
    df = pd.read_csv(csv_path)
    print(f"Loaded {len(df):,} rows from {csv_path}")

    # Connect and write
    with sqlite3.connect(db_path) as conn:
        df.to_sql(
            name=TABLE_NAME,
            con=conn,
            if_exists='replace',   # overwrite on re-run (safe for dev)
            index=False
        )

        # Verify
        count = conn.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}").fetchone()[0]
        cols = [row[1] for row in conn.execute(f"PRAGMA table_info({TABLE_NAME})")]

        print(f"\nTable '{TABLE_NAME}' created in {db_path}")
        print(f"  Rows: {count:,}")
        print(f"  Columns: {cols}")
        print("\nLoad complete ✓")
        print(f"\nTo query: sqlite3 {db_path}")
        print(f"  SELECT * FROM {TABLE_NAME} LIMIT 5;")


if __name__ == "__main__":
    load_to_sqlite()
