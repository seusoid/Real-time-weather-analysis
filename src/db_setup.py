import sqlite3
from pathlib import Path

# Ensure data directory exists
db_path = Path("data/weather.db")
db_path.parent.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS weather_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city TEXT NOT NULL,
    weather_time DATETIME NOT NULL,
    collected_at DATETIME NOT NULL,
    temperature_c REAL,
    humidity INTEGER,
    wind_speed REAL,
    pressure INTEGER,
    weather_condition TEXT,
    is_rainy INTEGER,
    is_extreme_temp INTEGER,
    UNIQUE(city, weather_time)
)
""")

conn.commit()
conn.close()

print("Database and table created successfully.")
