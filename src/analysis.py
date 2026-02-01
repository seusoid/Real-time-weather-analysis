import pandas as pd


class WeatherAnalyzer:
    def __init__(self, processed_file_path):
        self.processed_file_path = processed_file_path

    def load_data(self):
        df = pd.read_csv(self.processed_file_path)
        df["weather_time"] = pd.to_datetime(df["weather_time"])
        return df


    def add_features(self, df):
        df = df.copy()

        # Daily temperature range (max - min per city per day)
        df["date"] = df["weather_time"].dt.date

        daily_stats = (
            df.groupby(["city", "date"])["temperature_c"]
            .agg(["max", "min"])
            .reset_index()
        )

        daily_stats["temp_range"] = daily_stats["max"] - daily_stats["min"]

        df = df.merge(
            daily_stats[["city", "date", "temp_range"]],
            on=["city", "date"],
            how="left"
        )

        # Is rainy
        df["is_rainy"] = df["weather_condition"].str.lower().str.contains("rain")

        # Extreme temperature flag
        df["is_extreme_temp"] = (df["temperature_c"] > 35) | (df["temperature_c"] < 0)

        return df


    def temperature_trends(self, df):
        trend = (
            df.groupby(["city"])
            .resample("D", on="weather_time")["temperature_c"]
            .mean()
            .reset_index()
        )
        return trend


if __name__ == "__main__":
    analyzer = WeatherAnalyzer("data/processed/weather_master.csv")

    df = analyzer.load_data()
    df = analyzer.add_features(df)

    print(df)

    trend = analyzer.temperature_trends(df)
    print(trend)


