import requests
import pandas as pd
from datetime import datetime
import os




class WeatherCollector:
    def __init__(self, api_key, cities):
        self.api_key = api_key
        self.cities = cities
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def fetch_city_weather(self, city):
        params = {
            "q": city,
            "appid": self.api_key
        }

        response = requests.get(self.base_url, params=params)

        if response.status_code != 200:
            print(f"Failed to fetch data for {city}")
            return None

        data = response.json()

        weather_record = {
            "city": city,
            "temperature": data["main"]["temp"],   
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "wind_speed": data["wind"]["speed"],
            "weather_condition": data["weather"][0]["main"],
            "weather_time": datetime.fromtimestamp(data["dt"]),
            "collected_at": datetime.utcnow()
        }

        return weather_record

    def collect_all(self):
        records = []

        for city in self.cities:
            record = self.fetch_city_weather(city)
            if record:
                records.append(record)

        return records

    def save_raw_data(self, records):
        df = pd.DataFrame(records)

        os.makedirs("data/raw", exist_ok=True)

        file_path = f"data/raw/weather_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.csv"

        df.to_csv(file_path, index=False)
        

        return file_path


    

if __name__ == "__main__":
    import os
    from dotenv import load_dotenv

    load_dotenv()

    API_KEY = os.getenv("OPENWEATHER_API_KEY")
    
    
    cities = ["Lahore","Islamabad","Peshawar","Quetta","Multan","Faisalabad","Rawalpindi","Gujranwala","Sialkot","Lahore","Islamabad","Peshawar","Quetta","Multan","Faisalabad","Rawalpindi","Gujranwala","Sialkot"]

    collector = WeatherCollector(API_KEY, cities)
    data = collector.collect_all()
    path = collector.save_raw_data(data)
    print(f"Saved raw data to {path}")

    for record in data:
        print(record)
