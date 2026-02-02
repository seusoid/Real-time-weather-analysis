import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path("data/weather.db")

def query_db(query, params=None):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df
