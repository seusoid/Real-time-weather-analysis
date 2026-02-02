from fastapi import FastAPI, Query
from src.backend.db import query_db
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1️⃣ Get list of cities
@app.get("/cities")
def get_cities():
    df = query_db("SELECT DISTINCT city FROM weather_data")
    return df["city"].tolist()

# 2️⃣ Get weather data for city + date range
@app.get("/weather")
def get_weather(
    city: str = Query(...),
    start: str = Query(...),
    end: str = Query(...)
):
    query = """
    SELECT city, weather_time, temperature_c, humidity, wind_speed,
           pressure, weather_condition, is_rainy, is_extreme_temp
    FROM weather_data
    WHERE city = ? AND weather_time BETWEEN ? AND ?
    ORDER BY weather_time
    """
    df = query_db(query, params=(city, start, end))
    return df.to_dict(orient="records")

# 3️⃣ Optional: aggregated metrics (daily averages)
@app.get("/weather/daily")
def get_daily_weather(city: str = Query(...), start: str = Query(...), end: str = Query(...)):
    query = """
    SELECT city,
           date(weather_time) as day,
           AVG(temperature_c) as avg_temp,
           AVG(humidity) as avg_humidity,
           AVG(wind_speed) as avg_wind_speed
    FROM weather_data
    WHERE city = ? AND weather_time BETWEEN ? AND ?
    GROUP BY day
    ORDER BY day
    """
    df = query_db(query, params=(city, start, end))
    return df.to_dict(orient="records")
