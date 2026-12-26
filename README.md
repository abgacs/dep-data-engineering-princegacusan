# MakatiAir Insight: Urban Air Quality \& Health Correlation Engine

## Problem Statement

I want to answer: "How do traffic density patterns and micro-climate variables (temperature, humidity) correlate with hourly PM2.5 and PM10 fluctuations in Makati City, and how can this data accurately predict health-risk levels for office workers and commuters?"

## Audience

This project is for Makati City Local Government (LGU), urban planners, corporate sustainability officers in the Makati CBD, and Makati-based employees.

## KPI or Key Metric

The main metric I want to track is the Makati Air Quality Index (MAQI). A dynamic score that classifies localized health risk levels based on real-time sensor data integrated with local environmental factors.

## Likely Data Source

I will explore The WAQI (World Air Quality Index) API and the OpenWeatherMap API.
WAQI: https://waqi.info/#/c/4.333/7.871/2.3z
OpenWeatherMap: https://openweathermap.org/weathermap



## Possible Final Dashboard

The dashboard should help the audience quickly see a centralized dashboard that shows Air Quality Heatmaps for Makati, helping users identify the safest times to commute or walk within the city, while flagging High-Pollution windows for the Makati LGU.



## Data Source Notes

### Primary Source

* Name: World Air Quality Index (WAQI) API
* URL: https://aqicn.org/api/
* Format: JSON (REST API)
* Coverage: Provides real-time hourly air quality readings (PM2.5, PM10) for the Makati monitoring station (Station ID: makati)
* Why it fits the problem: This API provides the high-frequency time-series data required to correlate pollution levels with hourly environmental changes in Makati, enabling the calculation of a "Health Impact Score."
* Known limitations: Free tier rate limits (requires efficient polling); occasional downtime or "missing" hours for specific sensors in the network; data is dependent on the local sensor's maintenance status.

### Fallback Source

* Name: OpenWeatherMap API (Current Weather and Forecast)
* URL: https://openweathermap.org/api
* Format: JSON (REST API)
* Coverage: Provides meteorological parameters (temperature, humidity, atmospheric pressure, wind speed/direction) for the geographic coordinates of Makati City (14.5547° N, 121.0244° E).
* Why it could still work: It provides the critical meteorological context (e.g., wind speed and humidity) that influences air quality. Even if air quality sensor data has gaps, weather trends help explain general pollutant dispersion patterns.
* Known limitations: Data is derived from regional weather models and interpolation rather than street-level sensors; free tier has daily request limits; does not contain air quality data, only meteorological context.

### Data Ingestion 

To ensure a continuous, automated flow of data without manual intervention, the ingestion architecture is designed as follows:

- **Ingestion Architecture:** Scheduled Batch Processing.
- **Frequency:** Hourly ingestion cadence. Since the WAQI station broadcasts hourly sensor updates and weather attributes shift incrementally, polling both endpoints once every 60 minutes optimizes API limits while keeping the engine current.
- **Ingestion Mechanism:** A dedicated Python ingestion script (`scripts/ingest.py`) uses `requests` with retry handling to query both endpoints using environment variables (`.env`) for authorization tokens.
- **Storage Target (Raw Layer):** Every successful API hit writes an immutable, timestamped file into `data/raw/` (for example, `data/raw/waqi_makati_20260718_1800.json`). Retaining the unedited structural response supports reprocessing if transformation rules change.

## Milestone 2 — Data Collection & Ingestion 

### Ingestion Pipeline Overview
* **Ingestion Method:** Path A — API (Hardened with Retries)
* **Script Location:** `scripts/ingest.py`
* **Storage Location:** `data/raw/` (JSON files with immutable UTC timestamps)

### Data Sources & Metadata
1. **WAQI (World Air Quality Index) API**
   * **Source Endpoint:** `https://api.waqi.info/feed/makati/`
   * **Parameters:** `token` (authenticated via `.env`)
   * **Target:** Real-time AQI and individual pollutant readings (PM2.5, PM10, CO, NO2) for Makati.

2. **OpenWeatherMap API**
   * **Source Endpoint:** `https://api.openweathermap.org/data/2.5/weather`
   * **Parameters:** `lat=14.5547`, `lon=121.0244`, `units=metric`, `appid` (authenticated via `.env`)
   * **Target:** Meteorological contextual variables (Temperature, Humidity, Wind Speed, Pressure).

### Fault Tolerance & Security
* **Retry Strategy:** Built using `urllib3.util.Retry` attached to HTTP sessions (3 retries with exponential backoff on HTTP status codes 429, 500, 502, 503, 504).
* **Credential Protection:** API keys stored exclusively in local `.env` (ignored by `.gitignore`). Exception output automatically replaces sensitive API key strings with `********` to prevent console or log leaks.
* **Reproducibility:** Every saved raw JSON file is wrapped with an `_ingestion_metadata` header recording the source URL, fetch timestamp (UTC), and ingestion path method.

## Data Dictionary
For full details on field definitions, units, nested schema structures, and data types for all raw JSON extractions, refer to the dedicated documentation:
[**Data Dictionary (`data/data_dictionary.md`)**](data/data_dictionary.md)

---

## How to Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt

2. **Set API keys in a `.env` file at the repo root:**
   ```Code snippet
   WAQI_API_KEY=your_waqi_key_here
   OPENWEATHER_API_KEY=your_openweather_key_here

3. **Backfill the historical baseline first (n = 744, 2026-11-23 to 2026-12-23, UTC):**
   ```bash
   python scripts/backfill_history.py
   
4. **Run live ingestion script:**
   ```bash
   python scripts/ingest.py

5. **Run the transformation script:**
   ```bash
   python scripts/transform.py

-This pulls raw air quality and weather measurements for Makati City and saves the untouched JSON responses wrapped in an `_ingestion_metadata` envelope to `data/raw`.

-Parses raw JSON files, performs schema alignment and Data Quality checks, and saves the merged hourly dataset to `data/processed/makati_air_weather_hourly.csv`.


## Analytical Business Questions & SQL Queries

The project addresses three core analytical business questions using ANSI SQL queries defined in `scripts/queries.sql`:

1. **Question 1 (Air Quality Severity Distribution):** *How frequently does Makati experience each air quality health tier, and what is the average $PM_{2.5}$ level per tier?*
2. **Question 2 (Environmental Correlation):** *How do different weather conditions and relative humidity levels impact $PM_{2.5}$ concentrations and overall AQI in Makati?*
3. **Question 3 (Diurnal Pollution Trends):** *Which hours of the day experience the highest average air pollution ($PM_{2.5}$ and $PM_{10}$) in Makati?*

---

### How to Run the SQL Queries
Execute the business queries in `scripts/queries.sql` locally using the SQLite runner script

1. Install dependencies:
   ```bash
   pip install pandas

2. **Run the SQL Analysis:**
   ```bash
   python scripts/run_queries.py

Loads data/processed/makati_air_weather_hourly.csv into an in-memory DuckDB session and runs the analytical queries defined in scripts/queries.sql.

## Entity-Relationship Diagram (ERD) & Schema Plan

### Entity Relationship Diagram
```markdown
  - **Storage Location:** `data/processed/makati_air_weather_hourly.csv` (historical backfill baseline; live snapshot transforms write to `data/processed/makati_live_snapshots.csv`)
  
```mermaid
erDiagram
    RAW_WAQI_PAYLOAD {
        string observation_timestamp_utc FK
        float aqi
        float pm25
        float pm10
        float no2
        float co
    }
    RAW_OPENWEATHER_PAYLOAD {
        string observation_timestamp_utc FK
        float temperature_celsius
        float humidity_percent
        float pressure_hpa
        float wind_speed_mps
        string weather_condition
    }
    MAKATI_AIR_WEATHER_HOURLY {
        string observation_id PK
        string observation_timestamp_utc
        float aqi
        float pm25
        float pm10
        float no2
        float co
        float temperature_celsius
        float humidity_percent
        float pressure_hpa
        float wind_speed_mps
        string weather_condition
        string ingested_at_utc
    }

    RAW_WAQI_PAYLOAD ||--|| MAKATI_AIR_WEATHER_HOURLY : "joins on timestamp"
    RAW_OPENWEATHER_PAYLOAD ||--|| MAKATI_AIR_WEATHER_HOURLY : "joins on timestamp"
```

### Schema Plan & Entity Details

* **Raw Entities:**
  1. `RAW_WAQI_PAYLOAD`: Atmospheric pollutants extracted from WAQI API.
  2. `RAW_OPENWEATHER_PAYLOAD`: Meteorological measurements from OpenWeather API.
* **Processed Entity:**
  * **Table Name:** `makati_air_weather_hourly`
  * **Storage Location:** `data/processed/makati_air_weather_hourly.csv`
  * **Table Grain:** `1 row = 1 hourly observation for Makati City` (UTC hourly floor).
  * **Primary Key (PK):** `observation_id` (Composite surrogate hash: `makati_<timestamp>`).
  * **Join Mechanics:** Full/outer join between raw feeds on `observation_timestamp_utc`.

### Section 4: Milestone 4 — Exploratory Data Analysis & Insights 

```markdown
## Milestone 4 — Exploratory Data Analysis & Insights
- **Notebook:** `notebooks/01_eda_and_insights.ipynb`
- **Dataset:** `data/processed/makati_air_weather_hourly.csv` (`n = 744` hourly observations, `2026-11-23` to `2026-12-23`, UTC) backfilled via Open-Meteo Air Quality and Historical Weather APIs (`scripts/backfill_history.py`).
- **Key Highlights:**
  - **Reproducibility:** Uses a relative `Path.cwd()` parent-traversal loader (no hardcoded local paths), `.ipynb_checkpoints/` excluded via `.gitignore`, and outputs saved after `Kernel → Restart & Run All`.
  - **Summary & Distributions (`n = 744`):** `aqi` 19.0–50.0 (mean `31.05`, median `30.00`, IQR `9.00`), `pm25` 1.5–13.1 µg/m³ (mean `5.40`, median `5.10`), `wind_speed_mps` 0.00–5.76 m/s (mean `1.86`, median `1.56`), and weather mode `Clear` (357, 48.0%) ahead of `Clouds` (238, 32.0%) and `Rain` (149, 20.0%).
  - **Inference Check (Week 15):** Non-causal comparison of `wind_speed_mps`, `pm25`, and `aqi` across `Clear`, `Clouds`, and `Rain`, noting unmeasured confounders (traffic, wind direction, construction, regional haze, and grid/model bias) and single-month scope.
  - **Insights & Storytelling (Week 16):** Chart takeaways structured in `Observation → Implication → Possible Action`.
- **Phase 5 Track Selected:** Path B — Advanced EDA & Stakeholder Track.

---

## Milestone 5 — Path B: Advanced EDA, KPIs & Stakeholder Brief
This repository completes **Phase 5 (Path B — Advanced EDA & Stakeholder Track)** for the Makati City Air Quality & Weather Monitoring project.

### Key Deliverables
- **Analysis Notebook:** `notebooks/02_path_b_stakeholder_analysis.ipynb` (Weeks 17–19: segmentation, KPI tracking, and stakeholder brief)
- **Pipeline Script:** `scripts/analyze_path_b.py` (exports tables and figures to `output/` on `n = 744`)
- **KPI Definitions:** `output/kpi_definitions.csv` (4 KPIs with numerator, denominator, formula, and target — Elevated PM2.5 Rate `0.0%`, Good AQI Share `100.0%`, Low-Wind Risk Share `82.9%`, Data Completeness `100.0%`)
- **Segmentation Tables:**
  - `output/segment_weather.csv`
  - `output/segment_time_period.csv`
  - `output/segment_wind_regime.csv`
- **Stakeholder Brief:** Section 3 of `notebooks/02_path_b_stakeholder_analysis.ipynb`

### Reproducible Run Order
Run from the project root in order:
```bash
python scripts/backfill_history.py
python scripts/ingest.py
python scripts/transform.py
python scripts/analyze_path_b.py