# MakatiAir Insight — Dashboard Plan & Wireframe

**Target Output:** `dashboard/index.html` (deployed via GitHub Pages)  
**Target Audience:** Makati City LGU, urban planners, corporate sustainability officers, and commuters  
**Data Contract:** Built strictly from the pinned `n = 744` historical baseline (`2026-11-23` to `2026-12-23`, UTC) in `data/processed/makati_air_weather_hourly.csv` and M5 exports in `output/`.

---

## Layout Wireframe

## Section 1: Overview (Static KPI Cards)

**KPI 1 — Elevated PM2.5 Rate:** `0.0%` (`0 / 744` hours > 15 µg/m³ WHO 24-hr guideline; Target: `< 20%`)
**KPI 2 — Good AQI Share:** `100.0%` (`744 / 744` hours ≤ 50 AQI; Target: `>= 80%`)
**KPI 3 — Low-Wind Risk Share:** `82.9%` (`617 / 744` hours < 3.0 m/s; Monitor only)
**KPI 4 — Data Completeness:** `100.0%` (`744 / 744` valid rows; Target: `>= 95%`)

**Data Input:** `output/kpi_definitions.csv`
**Interactive vs. Static:** Static KPI summary cards.
**Live Data Separation:** Any reading from `data/processed/makati_live_snapshots.csv` renders in a separate "Latest Live Snapshot" pill outside the baseline KPI row.

## Section 2: Trends (Interactive Time-Series)

**Chart:** Hourly `AQI` and `PM2.5 (µg/m³)` line chart across all 744 UTC timestamps, with a dashed threshold line at 15 µg/m³ (WHO 24-hr PM2.5 guideline).
Question Answered: How did Makati's air quality fluctuate day-to-day during the baseline month, and did any hour cross the WHO PM2.5 guideline?

**Data Input:** `data/processed/makati_air_weather_hourly.csv`
Interactive vs. Static: Interactive (hover tooltips with timestamp, AQI, PM2.5, and wind speed; toggle traces on/off; zoom and pan).

## Section 3: Segments / Deep Dive

**1. Chart 3A — By Weather Condition**

**Data Input:** `output/segment_weather.csv`
**Question Answered:** How do AQI, PM2.5, and wind speed differ across `Clear`, `Clouds`, and `Rain`?
**Interactive vs. Static:** Interactive hover tooltips.

**2. Chart 3B — By Time Period (Diurnal Profile)**

**Data Input:** `output/segment_time_period.csv`
**Question Answered:** Which parts of the day have the cleanest vs. most elevated readings? (Includes callouts for the `~4:00 AM` cleanest window, `8:00–9:00 AM` morning rise, and `8:00–10:00 PM` evening rise, plus a scope note distinguishing hourly peaks from the broader Week 17 `groupby` bins.)
**Interactive vs. Static:** Interactive hover tooltips.

**3. Chart 3C — By Wind Regime**

**Data Input:** `output/segment_wind_regime.csv`
**Question Answered:** Does low wind (< 3.0 m/s) align with higher PM2.5 and AQI readings in Makati?
**Interactive vs. Static:** Interactive hover tooltips.


