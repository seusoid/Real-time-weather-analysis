# Weather Analysis Project

Collects, processes, and analyzes weather data for cities using the OpenWeatherMap API.

## What it does

- **Collect** — Fetches live weather (temp, humidity, pressure, wind, conditions) for cities like Lahore, Islamabad, Peshawar, Quetta, etc. Saves raw CSVs to `data/raw/`.
- **Process** — Merges raw files, converts temps to °C, deduplicates, and builds a master dataset in `data/processed/weather_master.csv`.
- **Analyze** — Adds features (daily temp range, rainy/extreme flags) and computes temperature trends.
- **Visualize** — Generates plots: average temp by city, weather condition distribution, temperature trends over time. Outputs go to `plots/`.

## Tech stack

- **Python 3**
- **requests** — OpenWeatherMap API calls
- **pandas** — Data loading, cleaning, aggregation
- **python-dotenv** — API key from `.env`
- **matplotlib** & **seaborn** — Charts and figures

## Setup

1. `pip install -r requirements.txt`
2. Create a `.env` with `OPENWEATHER_API_KEY=your_key`
3. Run from project root: `python src/collector.py`, then `python src/processor.py`, then `python src/visualize.py` (or use the analysis/visualize modules as needed).
