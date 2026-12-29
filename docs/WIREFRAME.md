# MakatiAir Insight — Dashboard Plan & Wireframe

**Target Output:** `dashboard/index.html` (deployed via GitHub Pages)  
**Target Audience:** Makati City LGU, urban planners, corporate sustainability officers, and commuters  
**Data Contract:** Built strictly from the pinned `n = 744` historical baseline (`2026-11-23` to `2026-12-23`, UTC) in `data/processed/makati_air_weather_hourly.csv` and M5 exports in `output/`.

---

## Layout Wireframe

| MakatiAir Insight — Baseline Dashboard (`dashboard/index.html`) |
| :--- |
| **Window:** `2026-11-23` to `2026-12-23` (UTC) · **Rows:** `n = 744` · **Live badge:** separate (`makati_live_snapshots.csv`) |

| KPI 1: 0.0% | KPI 2: 0.0% | KPI 3: 100.0% | KPI 4: 82.9% | KPI 5: 100.0% |
| :--- | :--- | :--- | :--- | :--- |
| Elevated PM2.5 (`0/31` days > 15 µg/m³) | Elevated PM10 (`0/31` days > 45 µg/m³) | Good AQI Share (`744/744` ≤ 50) | Low-Wind Share (`617/744` < 3.0 m/s) | Completeness (`744/744` valid) |

| Section 2: Hourly AQI, PM2.5 & PM10 Trend (Interactive Line Chart) |
| :--- |
| Traces: `AQI`, `PM2.5 (µg/m³)`, `PM10 (µg/m³)`, dashed WHO `15 µg/m³` (PM2.5) & `45 µg/m³` (PM10) guidelines · Hover, zoom, toggle series |

| Section 3A: Weather | Section 3B: Time Period | Section 3C: Wind Regime |
| :--- | :--- | :--- |
| `Clear` / `Clouds` / `Rain` (Interactive Bar: AQI, PM2.5, PM10) | Diurnal `~4 AM`, `8–9 AM`, `~11 AM` PM10, `8–10 PM` (Interactive Bar) | `< 3.0` vs `>= 3.0 m/s` (Interactive Bar: AQI, PM2.5, PM10) |

| Section 4: Key Insight & Limitations (Static Card) |
| :--- |
| 100% Good AQI, 0% WHO exceedances (PM2.5 & PM10), 82.9% low wind (context only); observational, non-causal baseline (`output/kpi_definitions.csv`). |

---

## Section 1: Overview (Static KPI Cards)

**KPI 1 — Elevated PM2.5 Rate:** `0.0%` (`0 / 31` days with avg PM2.5 > 15 µg/m³ WHO 24-hr guideline; Target: `< 20%`)  
**KPI 2 — Elevated PM10 Rate:** `0.0%` (`0 / 31` days with avg PM10 > 45 µg/m³ WHO 24-hr guideline; Target: `< 20%`)  
**KPI 3 — Good AQI Share:** `100.0%` (`744 / 744` hours ≤ 50 AQI; Target: `>= 80%`)  
**KPI 4 — Low-Wind Share:** `82.9%` (`617 / 744` hours < 3.0 m/s; Monitor only — weather context)  
**KPI 5 — Data Completeness:** `100.0%` (`744 / 744` expected hours with AQI, PM2.5, PM10, and wind; Target: `>= 95%`)

**Data Input:** `output/kpi_definitions.csv`  
**Interactive vs. Static:** Static KPI summary cards.  
**Live Data Separation:** Any reading from `data/processed/makati_live_snapshots.csv` renders in a separate "Latest Live Snapshot" pill outside the baseline KPI row.

## Section 2: Trends (Interactive Time-Series)

**Chart:** Hourly `AQI`, `PM2.5 (µg/m³)`, and `PM10 (µg/m³)` line chart across all 744 UTC timestamps, with dashed reference lines at `15 µg/m³` (WHO 24-hr PM2.5 guideline) and `45 µg/m³` (WHO 24-hr PM10 guideline).  
**Question Answered:** How did Makati's air quality and particulate levels (both fine PM2.5 and coarse PM10) fluctuate day-to-day during the baseline month, and did any daily average cross the WHO guidelines?

**Data Input:** `data/processed/makati_air_weather_hourly.csv`  
**Interactive vs. Static:** Interactive (hover tooltips with timestamp, AQI, PM2.5, PM10, and wind speed; toggle traces on/off; zoom and pan).

## Section 3: Segments / Deep Dive

1. **Chart 3A — By Weather Condition**
   - **Data Input:** `output/segment_weather.csv`
   - **Question Answered:** How do AQI, PM2.5, PM10, and wind speed differ across `Clear`, `Clouds`, and `Rain`? (`Clouds` highest across all three metrics; `Rain` lowest.)
   - **Interactive vs. Static:** Interactive hover tooltips.

2. **Chart 3B — By Time Period (Diurnal Profile)**
   - **Data Input:** `output/segment_time_period.csv`
   - **Question Answered:** Which parts of the day have the cleanest vs. most elevated readings? (Includes callouts for the `~4:00 AM` cleanest window, `8:00–9:00 AM` PM2.5 morning rise, `~11:00 AM` PM10 late-morning peak, and `8:00–10:00 PM` evening rise, plus a scope note distinguishing hourly peaks from the broader Week 17 `groupby` bins.)
   - **Interactive vs. Static:** Interactive hover tooltips.

3. **Chart 3C — By Wind Regime**
   - **Data Input:** `output/segment_wind_regime.csv`
   - **Question Answered:** How do PM2.5, PM10, and AQI compare between `Calm (< 3 m/s)` and `Breezy (>= 3 m/s)` hours? (Mean AQI is nearly identical, while calm hours recorded slightly *lower* average PM2.5 and PM10 than breezy hours.)
   - **Interactive vs. Static:** Interactive hover tooltips.

## Section 4: Key Insight & Limitations (Static Card)

**One-Sentence Takeaway:** Across the pinned 31-day baseline (`n = 744`, Nov 23 – Dec 23, 2026 UTC), Makati stayed within Good AQI (`100.0%`) with zero days exceeding the WHO 24-hr guidelines for PM2.5 (`15 µg/m³`, peaking at `13.1 µg/m³`) or PM10 (`45 µg/m³`, peaking at `19.3 µg/m³`); although `82.9%` of hours had calm winds (`< 3.0 m/s`), calm hours did not show higher particulates, pointing instead to time of day (`8–9 AM` / `8–10 PM` rises, `~11 AM` PM10 peak) and weather (`Clouds` highest, `Rain` lowest).

**Scope & Limitations:** Observational, single-month baseline sourced from Open-Meteo historical grid estimates. Unmeasured confounders (traffic density, wind direction, construction, regional haze, and grid/model bias) apply; findings are descriptive, not causal or clinical predictions.

---

## Required Data Inputs Summary

| Section | Input File | Interaction Mode |
| :--- | :--- | :--- |
| Section 1 — Overview KPIs | `output/kpi_definitions.csv` | Static cards |
| Section 2 — Hourly Trends | `data/processed/makati_air_weather_hourly.csv` | Interactive time-series |
| Section 3A — Weather Segment | `output/segment_weather.csv` | Interactive bar chart |
| Section 3B — Time-Period Segment | `output/segment_time_period.csv` | Interactive bar chart |
| Section 3C — Wind-Regime Segment | `output/segment_wind_regime.csv` | Interactive bar chart |
