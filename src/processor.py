import pandas as pd
import sqlite3
from pathlib import Path
from datetime import datetime

class WeatherProcessor:
    def __init__(self, raw_folder="data/raw", processed_folder="data/processed", db_path="data/weather.db"):
        self.raw_folder = Path(raw_folder)
        self.processed_folder = Path(processed_folder)
        self.db_path = Path(db_path)
        self.processed_folder.mkdir(exist_ok=True, parents=True)
    
    def load_latest_raw(self):
        """Load latest raw CSV"""
        raw_files = sorted(self.raw_folder.glob("*.csv"))
        if not raw_files:
            raise FileNotFoundError("No raw CSV files found.")
        return pd.read_csv(raw_files[-1])

    def compute_features(self, df):
        # Convert temperature to Celsius if missing
        if "temperature_c" not in df.columns:
            if "temperature" in df.columns:
                df["temperature_c"] = df["temperature"] - 273.15
            else:
                raise ValueError("No temperature column found in raw CSV")

        # Compute rainy days
        rain_keywords = ["rain", "drizzle", "thunderstorm"]
        df["is_rainy"] = df["weather_condition"].str.lower().apply(
            lambda x: 1 if any(word in x for word in rain_keywords) else 0
        )

        # Compute extreme temperature
        df["is_extreme_temp"] = df["temperature_c"].apply(lambda t: 1 if (t < 0 or t > 35) else 0)

        return df


    def save_csv(self, df):
        """Save processed CSV as backup"""
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        file_path = self.processed_folder / f"weather_processed_{timestamp}.csv"
        df.to_csv(file_path, index=False)
        print(f"Processed CSV saved: {file_path}")

    def save_sqlite(self, df):
        """Insert processed data into SQLite"""
        conn = sqlite3.connect(self.db_path)
        insert_query = """
        INSERT OR IGNORE INTO weather_data (
            city, weather_time, collected_at, temperature_c, humidity,
            wind_speed, pressure, weather_condition, is_rainy, is_extreme_temp
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        rows = df[[
            "city", "weather_time", "collected_at", "temperature_c",
            "humidity", "wind_speed", "pressure", "weather_condition",
            "is_rainy", "is_extreme_temp"
        ]].values.tolist()
        conn.executemany(insert_query, rows)
        conn.commit()
        conn.close()
        print(f"{len(rows)} rows inserted into SQLite DB.")

    def process(self):
        df = self.load_latest_raw()
        df = self.compute_features(df)
        self.save_csv(df)
        self.save_sqlite(df)
        return df

if __name__ == "__main__":
    processor = WeatherProcessor()
    df = processor.process()
    print(df.head())
