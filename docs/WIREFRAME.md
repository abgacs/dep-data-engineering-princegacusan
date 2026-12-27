# MakatiAir Insight — Dashboard Plan & Wireframe

**Target Output:** `docs/index.html` (published via GitHub Pages from `main` → `/docs`)  
**Target Audience:** Makati City LGU, urban planners, corporate sustainability officers, and commuters  
**Data Contract:** Built strictly from the pinned `n = 744` historical baseline (`2026-11-23` to `2026-12-23`, UTC) in `data/processed/makati_air_weather_hourly.csv` and M5 exports in `output/`.

---

## Layout Wireframe

```text
+-------------------------------------------------------------------+
|  MakatiAir Insight: Urban Air Quality & Micro-Climate Baseline    |
|  Window: 2026-11-23 to 2026-12-23 (UTC)  |  n = 744 observations  |
+-------------------------------------------------------------------+
| [KPI 1: 0.0%]    [KPI 2: 100.0%]   [KPI 3: 82.9%]  [KPI 4: 100%]  |
| Elevated PM2.5   Good AQI Share    Low-Wind Risk   Completeness   |
| (0/744 >15µg/m³) (744/744 ≤50)     (617/744 <3m/s) (744/744 ok)   |
+-------------------------------------------------------------------+
|  Section 2: Hourly AQI & PM2.5 Trend (Interactive Line Chart)     |
|  [ Time-series plot with WHO 15 µg/m³ dashed guideline line ]     |
+-------------------------------------------------------------------+
|  Section 3: Segmentation Deep Dive                                |
|  +-----------------+  +--------------------+  +-----------------+ |
|  | 3A: By Weather  |  | 3B: By Time Period |  | 3C: Wind Regime | |
|  | Clear / Clouds  |  | Diurnal Profile    |  | Low vs. Mod Wind| |
|  | / Rain          |  | (~4AM, 8-9AM,      |  | (< 3.0 m/s vs.  | |
|  |                 |  |  8-10PM callouts)  |  |  >= 3.0 m/s)    | |
|  +-----------------+  +--------------------+  +-----------------+ |
+-------------------------------------------------------------------+
|  Section 4: Key Insight & Scope / Limitations                     |
|  One-sentence takeaway + observational / non-causal caveat note   |
+-------------------------------------------------------------------+