import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set(style="whitegrid")


class WeatherVisualizer:
    def __init__(self, processed_file_path):
        self.processed_file_path = processed_file_path

    def load_data(self):
        df = pd.read_csv(self.processed_file_path)
        df["weather_time"] = pd.to_datetime(df["weather_time"])
        return df

    def city_temperature_bar(self, df):
        avg_temp = df.groupby("city")["temperature_c"].mean().reset_index()

        plt.figure(figsize=(8,5))
        sns.barplot(x="city", y="temperature_c", data=avg_temp, palette="coolwarm")
        plt.title("Average Temperature by City")
        plt.ylabel("Temperature (°C)")
        plt.xlabel("City")

        os.makedirs("plots", exist_ok=True)
        plt.savefig("plots/avg_temp_by_city.png", dpi=300)
        plt.show()

    def weather_condition_pie(self, df):
        condition_counts = df["weather_condition"].value_counts()

        plt.figure(figsize=(6,6))
        plt.pie(condition_counts, labels=condition_counts.index, autopct='%1.1f%%', startangle=140)
        plt.title("Weather Condition Distribution")
        plt.savefig("plots/weather_condition_pie.png", dpi=300)
        plt.show()

    def temperature_trends(self, df):
        plt.figure(figsize=(10,5))

        for city in df["city"].unique():
            city_data = df[df["city"]==city]
            plt.plot(city_data["weather_time"], city_data["temperature_c"], marker='o', label=city)

        plt.title("Temperature Trends Over Time")
        plt.xlabel("Time")
        plt.ylabel("Temperature (°C)")
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("plots/temperature_trends.png", dpi=300)
        plt.show()

if __name__ == "__main__":
    from src.analysis import WeatherAnalyzer

    analyzer = WeatherAnalyzer("data/processed/weather_master.csv")
    df = analyzer.load_data()
    df = analyzer.add_features(df)

    viz = WeatherVisualizer("data/processed/weather_master.csv")
    viz.city_temperature_bar(df)
    viz.weather_condition_pie(df)
    viz.temperature_trends(df)
