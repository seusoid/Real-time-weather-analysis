import pandas as pd
import os
from glob import glob


class WeatherProcessor:
    def __init__(self, raw_folder="data/raw"):
        self.raw_folder = raw_folder
        self.processed_path = "data/processed/weather_master.csv"

    def load_all_raw(self):
        # Get all CSV files in raw folder
        all_files = glob(os.path.join(self.raw_folder, "*.csv"))
        df_list = [pd.read_csv(f) for f in all_files]
        df = pd.concat(df_list, ignore_index=True)
        return df


    def process(self):
        df = self.load_all_raw()

        # Convert timestamps
        df["weather_time"] = pd.to_datetime(df["weather_time"])
        df["collected_at"] = pd.to_datetime(df["collected_at"])

        # Convert temperature from Kelvin to Celsius
        df["temperature_c"] = df["temperature"] - 273.15

        # Drop raw temperature (optional but clean)
        df.drop(columns=["temperature"], inplace=True)

        # Remove duplicates
        df.drop_duplicates(
            subset=["city", "weather_time"],
            inplace=True
        )

        os.makedirs("data/processed", exist_ok=True)

        # Append to master dataset
        if os.path.exists(self.processed_path):
            master_df = pd.read_csv(self.processed_path)
            master_df["weather_time"] = pd.to_datetime(master_df["weather_time"])
            master_df["collected_at"] = pd.to_datetime(master_df["collected_at"])

            df = pd.concat([master_df, df], ignore_index=True)

        df.to_csv(self.processed_path, index=False)

        return df

if __name__ == "__main__":
    processor = WeatherProcessor("data/raw")
    df = processor.process()
    print(df.head())
