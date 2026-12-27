Dashboard Plan (Wireframe for dashboard/index.html)
Target Audience: Makati City LGU, urban planners, corporate sustainability officers, and commuters.

Data Contract: Built strictly from the pinned n = 744 historical baseline (data/processed/makati_air_weather_hourly.csv) and M5 exports (output/kpi_definitions.csv, output/segment_*.csv).

Section 1: Overview (Top Row — Static KPI Cards)
KPI 1 — Elevated PM2.5 Rate: 0.0% (0 / 744 hours > 15 µg/m³ WHO 24-hr guideline; Target: < 20%)

KPI 2 — Good AQI Share: 100.0% (744 / 744 hours ≤ 50 AQI; Target: >= 80%)

KPI 3 — Low-Wind Risk Share: 82.9% (617 / 744 hours < 3.0 m/s; Monitor only)

KPI 4 — Data Completeness: 100.0% (744 / 744 valid rows; Target: >= 95%)

Sub-header Badge: Baseline window 2026-11-23 to 2026-12-23 (UTC) · n = 744 hourly observations (optional future slot: separate "Latest Live Snapshot" pill fed from makati_live_snapshots.csv so it never mixes with baseline KPIs).

Section 2: Trends (Interactive Time-Series)
Chart: Line chart — Hourly AQI and PM2.5 (µg/m³) across all 744 UTC timestamps, with a dashed red threshold line at 15 µg/m³ (WHO 24-hr PM2.5 guideline).

Question answered: How did Makati's air quality fluctuate day-to-day during the baseline month, and did any hour cross the WHO PM2.5 guideline?

Interactive vs. Static: Interactive (hover tooltips showing exact timestamp, AQI, PM2.5, and wind speed; toggle traces on/off; zoom/pan).

Section 3: Segments / Deep Dive (Side-by-Side Comparison Grid)
Three clean bar/comparison charts wired directly to your M5 CSV exports:

Chart A — By Weather Condition (output/segment_weather.csv)

Question answered: How do AQI, PM2.5, and wind speed differ across Clear, Clouds, and Rain?

Interactive vs. Static: Interactive hover tooltips.

Chart B — By Time Period / Diurnal Profile (output/segment_time_period.csv)

Question answered: Which parts of the day have the cleanest vs. most elevated readings? (Highlighting the ~4:00 AM cleanest window, 8:00–9:00 AM morning rise, and 8:00–10:00 PM evening rise, with the binning scope note matching M5.)

Interactive vs. Static: Interactive hover tooltips.

Chart C — By Wind Regime (output/segment_wind_regime.csv)

Question answered: Does low wind (< 3.0 m/s) align with higher PM2.5/AQI readings in Makati?

Interactive vs. Static: Interactive hover tooltips.

Section 4: Key Insight & Methodology Footer (Static Text Card)
One-sentence takeaway: Across the pinned 31-day baseline (n = 744, Nov 23 – Dec 23, 2026 UTC), Makati stayed within Good AQI (100%) and below the WHO PM2.5 guideline (0% elevated hours), yet 82.9% of hours experienced low-wind conditions (< 3.0 m/s)—meaning pollution can build up quickly during morning (8–9 AM) and evening (8–10 PM) rush-hour windows when dispersion is weak.

Scope & Limitations note: Observational, single-month baseline from Open-Meteo historical data; unmeasured confounders (traffic volume, wind direction, construction, regional haze) apply. Not a causal or clinical forecast.
