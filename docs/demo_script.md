Demo Script (3-5 Minutes)
[Opening — Problem & Audience]

"Hi everyone, this is MakatiAir Insight. Makati commuters, residents, local planners, and city officials need to know when air quality is cleanest to plan outdoor activities. My core question was: how do PM2.5, PM10, and AQI vary with weather and time of day in Makati City, and when were levels lowest? Note that I focused on weather and time of day—traffic counts and health-risk prediction were outside the scope of this dataset."

[Data Source & Pipeline]

"The analysis covers 744 hourly observations from November 23 to December 23, 2026 (UTC) at a single Makati coordinate (14.5547, 121.0244), sourced from the Open-Meteo Air Quality and Historical Weather APIs—which require no API key. It's important to note that these are modelled estimates, not street-level sensor readings.

For the pipeline: backfill_history.py collects and merges the hourly air and weather data into makati_air_weather_hourly.csv. From there, analyze_path_b.py generates the KPI and segment tables in output/, run_queries.py validates them using SQLite, and build_dashboard.py compiles dashboard/index.html, which deploys automatically to GitHub Pages via GitHub Actions. Optional live snapshots from WAQI and OpenWeatherMap are kept completely separate in makati_live_snapshots.csv."

[Key Findings]

"Across the full month, all 744 hours registered Good US AQI (0–50), and not a single hour exceeded the WHO 24-hour reference limits of 15 µg/m³ for PM2.5 or 45 µg/m³ for PM10. PM2.5 was lowest around 04:00 and peaked around 20:00 Manila time, right inside the 8–10 PM evening rush-hour window (compared to the 8–9 AM morning rush hour). Rainy and humid hours had lower PM2.5, while warmer and windier hours were slightly higher."

[Dashboard Walkthrough]
(Share your screen on [https://abgacs.github.io/dep-data-engineering-princegacusan/](https://abgacs.github.io/dep-data-engineering-princegacusan/) and scroll steadily)

"Here is the live dashboard:

Top KPI Cards: Right at the top are the 5 KPI cards giving commuters and planners the executive summary at a glance—confirming 100% Good AQI and our monthly low/peak figures.

Interactive Daily Map: Next is the Leaflet and OpenStreetMap daily map with a date picker. You can pick any date in the window to check that day's health rating. Remember, it marks one estimate coordinate rather than differences across barangays.

Trend Charts: Scrolling down, the hourly trend chart highlights the diurnal pattern—lowest at 04:00, highest at 20:00—plotted against the WHO reference lines.

Segments & Actions: Finally, we compare Clear, Cloudy, and Rainy conditions alongside temperature and wind segments, paired with practical suggested actions for residents and local planners."

[Limitations & Next Steps]

"To wrap up: this dataset covers just one month of one season at a single coordinate, with no traffic counts, wind direction, or health data—and comparisons don't prove causation. For next steps, I plan to collect multiple months across seasons, integrate street-level sensors and traffic counts, schedule automated live collection, and test a health-risk score once there's enough data. Thank you—I'm happy to take questions."

Possible Q&As:
Q1: Does weather cause these differences in PM2.5?
A: "Not proven by this analysis. These are observational comparisons across one month, and unmeasured factors—like traffic volume, atmospheric boundary-layer height, or wind direction—could explain part of the pattern."

Q2: Why is there no city-wide heatmap on the map?
A: "The Open-Meteo dataset covers a single coordinate (14.5547, 121.0244). Plotting a heatmap would invent spatial differences within Makati City that aren't actually in the data."

Q3: Why didn't you mix the WAQI live data into the main charts?
A: "WAQI reports pollutant values as AQI index numbers rather than µg/m³, so comparing or merging them directly with Open-Meteo mass concentrations would distort the results. Keeping them isolated in makati_live_snapshots.csv preserves the integrity of the 744-hour baseline."

Q4: Why did you use WHO 24-hour limits against hourly readings?
A: "I used the WHO 24-hour thresholds (15 µg/m³ PM2.5 and 45 µg/m³ PM10) strictly as conservative reference benchmarks so readers have a recognizable health standard for evaluating hourly spikes. I note that assumption explicitly in both the README and the dashboard."

Q5: Why were windy hours not cleaner in this dataset?
A: "In this specific one-month window, windier hours actually showed slightly higher PM2.5 alongside warmer temperatures. Without wind direction data or a multi-season sample, we can't tell whether wind was carrying regional haze in or simply coinciding with daytime mixing and traffic—so I report the correlation without claiming a mechanism."

Q6: How reproducible is the dashboard?
A: "Fully reproducible. The backfill script is pinned to 2026-11-23 through 2026-12-23 UTC so n = 744 stays consistent every time someone runs backfill_history.py, analyze_path_b.py, run_queries.py, and build_dashboard.py. The one exception is that static KPI labels and stakeholder copy in dashboard/index.html are hardcoded rather than dynamically templated, which is also noted under Limitations."

Q7: What happens if someone opens the dashboard offline?
A: "The KPIs, charts, segments, and recommendations load normally, though the Leaflet/OpenStreetMap map tiles require an internet connection to render."
