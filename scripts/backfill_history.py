"""
Backfill hourly Makati City air quality & weather history for the pinned
2026-11-23 to 2026-12-23 (UTC) baseline window.
Sources (no API keys required):
- Open-Meteo Air Quality History API (PM2.5, PM10, NO2, CO, US AQI)
- Open-Meteo Historical Weather API (temp, humidity, wind speed, WMO weather code)
"""

import json
from pathlib import Path
import pandas as pd
import requests

LAT = 14.5547
LON = 121.0244

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
RAW_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

start_date_str = "2026-11-23"
end_date_str = "2026-12-23"

print(f"Fetching hourly history from {start_date_str} to {end_date_str} (UTC)...")

# This script produces the dataset behind the notebooks, SQL, KPIs and dashboard.
# 1. Open-Meteo Air Quality API (hourly PM2.5, PM10, NO2, CO, US AQI)
aq_url = (
    "https://air-quality-api.open-meteo.com/v1/air-quality"
    f"?latitude={LAT}&longitude={LON}"
    f"&start_date={start_date_str}&end_date={end_date_str}"
    "&hourly=pm2_5,pm10,nitrogen_dioxide,carbon_monoxide,us_aqi"
    "&timezone=UTC"
)
aq_resp = requests.get(aq_url, timeout=30)
aq_resp.raise_for_status()
aq_json = aq_resp.json()

with open(RAW_DIR / f"openmeteo_air_history_{start_date_str}_to_{end_date_str}.json", "w", encoding="utf-8") as f:
    json.dump(aq_json, f)

# 2. Open-Meteo Historical Weather API
wx_url = (
    "https://archive-api.open-meteo.com/v1/archive"
    f"?latitude={LAT}&longitude={LON}"
    f"&start_date={start_date_str}&end_date={end_date_str}"
    "&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
    "&wind_speed_unit=ms&timezone=UTC"
)
wx_resp = requests.get(wx_url, timeout=30)
wx_resp.raise_for_status()
wx_json = wx_resp.json()

with open(RAW_DIR / f"openmeteo_weather_history_{start_date_str}_to_{end_date_str}.json", "w", encoding="utf-8") as f:
    json.dump(wx_json, f)

# 3. Parse Air Quality JSON
aq_hourly = aq_json.get("hourly", {})
df_aq = pd.DataFrame(
    {
        "timestamp_utc": pd.to_datetime(aq_hourly["time"], utc=True).strftime("%Y-%m-%dT%H:%M:%S+00:00"),
        "aqi": aq_hourly["us_aqi"],
        "pm25": aq_hourly["pm2_5"],
        "pm10": aq_hourly["pm10"],
        "no2": aq_hourly["nitrogen_dioxide"],
        "co": aq_hourly["carbon_monoxide"],
    }
)

# 4. Parse Weather JSON
# Group WMO weather codes into broad labels. Codes 0-1 are clear, 2-3 cloudy;
# drizzle and showers count as rain.
def wmo_to_condition(code) -> str:
    if code in (0, 1):
        return "Clear"
    if code in (2, 3):
        return "Clouds"
    if code in (45, 48):
        return "Fog"
    if code in (51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82):
        return "Rain"
    if code in (95, 96, 99):
        return "Thunderstorm"
    return "Other"

wx_hourly = wx_json.get("hourly", {})
df_wx = pd.DataFrame(
    {
        "timestamp_utc": pd.to_datetime(wx_hourly["time"], utc=True).strftime("%Y-%m-%dT%H:%M:%S+00:00"),
        "temp_c": wx_hourly["temperature_2m"],
        "humidity_pct": wx_hourly["relative_humidity_2m"],
        "wind_speed_mps": wx_hourly["wind_speed_10m"],
        "weather_condition": [wmo_to_condition(c) for c in wx_hourly["weather_code"]],
    }
)

# 5. Merge on hourly UTC timestamp and save.
# Rows missing aqi, pm25 or wind are dropped here, so later completeness checks
# on those columns cannot detect gaps. Compare the row count with 744 instead.
df_merged = (
    pd.merge(df_aq, df_wx, on="timestamp_utc", how="inner")
    .dropna(subset=["aqi", "pm25", "wind_speed_mps"])
    .sort_values("timestamp_utc")
)
out_path = PROCESSED_DIR / "makati_air_weather_hourly.csv"
df_merged.to_csv(out_path, index=False)

print(f"Done! Saved {len(df_merged)} hourly rows to {out_path}")
print(df_merged.head(3))
