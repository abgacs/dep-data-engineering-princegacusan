# MakatiAir Insight

End-to-end data pipeline and interactive GitHub Pages dashboard analyzing 744 hours of Makati City air quality and weather (Nov 23 – Dec 23, 2026 UTC).
Built to explore how weather conditions and time of day shape PM2.5, PM10, and AQI—from Open-Meteo collection to stakeholder insights.

**Live dashboard:** [MakatiAir Insight](https://abgacs.github.io/dep-data-engineering-princegacusan/)

## Problem
How do PM2.5, PM10 and AQI vary with weather and time of day in Makati City, and when were levels lowest?

The original question also covered traffic and health-risk prediction. Neither is included.

## Audience
Makati commuters and residents, local planners and the city government.

## Data Source
| Source | Used for | Key needed |
| --- | --- | --- |
| Open-Meteo Air Quality and Historical Weather APIs | Analysis and dashboard | No |
| WAQI and OpenWeatherMap | Optional live snapshots only | Yes |

The analysis covers 744 hours, 23 November to 23 December 2026 (UTC), at 14.5547, 121.0244. These are modelled estimates, not street sensor readings.

Main columns: `timestamp_utc`, `aqi` (US AQI), `pm25`, `pm10`, `no2`, `co` (µg/m³), `temp_c`, `humidity_pct`, `wind_speed_mps`, `weather_condition`. See `data/data_dictionary.md`.

## Pipeline
```
backfill_history.py -> data/processed/makati_air_weather_hourly.csv
    -> analyze_path_b.py   -> output/*.csv
    -> run_queries.py      -> SQL results (SQLite)
    -> build_dashboard.py  -> dashboard/index.html

ingest.py -> data/raw/ -> transform.py -> makati_live_snapshots.csv (optional)
```

## Analysis
- `notebooks/01_eda_and_insights.ipynb`: distributions, hourly pattern and weather comparisons.
- `notebooks/02_path_b_stakeholder_analysis.ipynb`: segments, KPIs and stakeholder brief.

Findings for this month:
- All 744 hours had Good AQI (0–50 US scale). No hour exceeded 15 µg/m³ PM2.5 or 45 µg/m³ PM10 (WHO 24-hour reference limits).
- PM2.5 was lowest around 04:00 and highest around 20:00 Manila time, falling within the 8–10 PM evening rush-hour window (morning rush hour: 8–9 AM).
- Rainy and humid hours had lower PM2.5. Warmer and windier hours had higher PM2.5.

## Dashboard
`dashboard/index.html` is deployed via GitHub Actions to GitHub Pages and displays 5 KPI cards, an interactive Leaflet/OpenStreetMap daily map with a date picker and health rating, trend charts with WHO reference lines, weather/time segment comparisons, and suggested actions. The map marks one estimate point (`14.5547, 121.0244`), not differences within the city, and requires an internet connection for map tiles.

## Repository Structure
- `dashboard/index.html` — interactive web dashboard deployed to GitHub Pages
- `data/` — raw/processed datasets and `data_dictionary.md`
- `docs/` — dashboard wireframe and stakeholder brief
- `notebooks/` — EDA and Path B stakeholder analysis notebooks
- `output/` — exported CSV summaries (rewritten by Notebook 02)
- `scripts/` — backfill, ingestion, transformation, query, and build scripts

## How To Run
From the repo root, with Python 3:

```
pip install -r requirements.txt
python scripts/backfill_history.py
python scripts/analyze_path_b.py
python scripts/run_queries.py
python scripts/build_dashboard.py
```

Then open `dashboard/index.html`. Run the notebooks with **Restart & Run All**. Notebook 02 rewrites the files in `output/`.

Optional live data: put `WAQI_API_KEY` and `OPENWEATHER_API_KEY` in a `.env` file, then run `python scripts/ingest.py` and `python scripts/transform.py`.

## Limitations
Assumptions:
- One coordinate represents Makati City.
- AQI of 0-50 means Good (US scale).
- WHO 24-hour limits are used as a reference for hourly values.
- Static KPI labels and stakeholder copy in `dashboard/index.html` are hardcoded rather than dynamically templated.

Limits:
- One month of one season, so results may not apply to other months.
- Comparisons do not show cause.
- No traffic, wind direction or health data.
- WAQI pollutant values are AQI index numbers and cannot be compared with Open-Meteo µg/m³.
- Rows with missing AQI, PM2.5 or wind are removed during backfill.
- Text and numbers in the dashboard outside the charts and daily map are written by hand.

## Next Steps
- Collect more months.
- Add street-level sensors and traffic counts.
- Schedule live collection.
- Test a health-risk score once there is more data.
