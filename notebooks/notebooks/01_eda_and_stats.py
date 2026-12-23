# Week 13: Descriptive Statistics & Data Understanding — MakatiAir

from pathlib import Path
import pandas as pd
import numpy as np

DATA_PATH = Path("../data/processed/makati_air_weather_hourly.csv")
# Fallback if running notebook from repo root instead of notebooks/
if not DATA_PATH.exists():
    DATA_PATH = Path("data/processed/makati_air_weather_hourly.csv")

df = pd.read_csv(DATA_PATH)
df["observation_timestamp_utc"] = pd.to_datetime(df["observation_timestamp_utc"], utc=True)

print(f"Dataset shape: {df.shape[0]} rows x {df.shape[1]} columns")
print(f"Time range (UTC): {df['observation_timestamp_utc'].min()}  -->  {df['observation_timestamp_utc'].max()}")
print("\nMissing values per column:")
print(df.isna().sum()[df.isna().sum() >= 0])

numeric_cols = [
    "aqi", "pm25", "pm10", "no2", "co",
    "temperature_celsius", "humidity_percent", "pressure_hpa", "wind_speed_mps"
]
# Keep only columns present and with at least 1 non-null value
available_numeric = [c for c in numeric_cols if c in df.columns and df[c].notna().any()]

summary = df[available_numeric].describe(percentiles=[0.25, 0.5, 0.75]).T
summary["variance"] = df[available_numeric].var()
summary["skewness"] = df[available_numeric].skew()
summary["iqr"] = summary["75%"] - summary["25%"]

# Reorder for readability
summary = summary[["count", "mean", "50%", "std", "variance", "min", "25%", "75%", "max", "iqr", "skewness"]]
summary = summary.rename(columns={"50%": "median"})
summary.round(2)

def find_iqr_outliers(data: pd.DataFrame, col: str) -> dict:
    s = data[col].dropna()
    if len(s) < 4:
        return {"metric": col, "n_valid": len(s), "lower_bound": np.nan, "upper_bound": np.nan, "outlier_count": 0}
    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outliers = s[(s < lower) | (s > upper)]
    return {
        "metric": col,
        "n_valid": len(s),
        "lower_bound": round(lower, 2),
        "upper_bound": round(upper, 2),
        "outlier_count": int(len(outliers)),
        "outlier_pct": round(100 * len(outliers) / len(s), 2),
    }

outlier_report = pd.DataFrame([find_iqr_outliers(df, c) for c in available_numeric])
outlier_report

if "weather_condition" in df.columns:
    freq = df["weather_condition"].value_counts(dropna=False)
    pct = df["weather_condition"].value_counts(normalize=True, dropna=False) * 100
    weather_summary = pd.DataFrame({"count": freq, "percent": pct.round(2)})
    print("Mode (most common weather_condition):", df["weather_condition"].mode().tolist())
    display(weather_summary)

print("=== QUICK STATS FOR MARKDOWN INTERPRETATION ===")
for c in available_numeric:
    s = df[c].dropna()
    skew = s.skew() if len(s) >= 3 else float("nan")
    shape = "approx. symmetric" if pd.isna(skew) else ("right-skewed" if skew > 0.5 else ("left-skewed" if skew < -0.5 else "approx. symmetric"))
    print(f"- {c}: n={len(s)}, mean={s.mean():.2f}, median={s.median():.2f}, std={s.std():.2f}, min={s.min():.2f}, max={s.max():.2f}, skew={skew:.2f} ({shape})")

## Summary Statistics

### Dataset Context
- **Total hourly rows:** `<N>` observations from `<start_date>` to `<end_date>` (UTC).
- **Missing data note:** Any `NaN` values come from sensors that did not report during a given hour; all summary statistics below are calculated over non-null observations.

### Key Measure 1: Air Quality (`aqi`, `pm25`, `pm10`)
- **Mean vs. Median:** `aqi` mean `<val>` vs. median `<val>` | `pm25` mean `<val>` vs. median `<val>` | `pm10` mean `<val>` vs. median `<val>`
- **Min / Max:** `aqi` (`<min>` / `<max>`), `pm25` (`<min>` / `<max>`), `pm10` (`<min>` / `<max>`)
- **Spread (Std Dev / IQR):** `<std>` / `<iqr>`
- **Skew & Outliers:** `<mention if mean > median (right-skewed) and how many IQR outliers were flagged>`
- **Plain-language interpretation:** `<e.g., Typical air quality stays around the median, while occasional high spikes pull the average upward. Because of those spikes, the median is a more reliable "typical hour" measure than the mean.>`

### Key Measure 2: Weather Drivers (`temperature_celsius`, `humidity_percent`, `wind_speed_mps`, `pressure_hpa`)
- **Mean vs. Median:** `temp` `<mean>` vs. `<median>` °C | `humidity` `<mean>` vs. `<median>` % | `wind_speed` `<mean>` vs. `<median>` m/s
- **Min / Max:** `temp` (`<min>` / `<max>` °C), `humidity` (`<min>` / `<max>` %), `wind_speed` (`<min>` / `<max>` m/s)
- **Plain-language interpretation:** `<e.g., Temperature and humidity reflect Makati's warm, humid urban climate, while low or steady wind speeds indicate periods where pollutants are less likely to disperse quickly.>`

### Categorical Measure: `weather_condition`
- **Mode (most common):** `<top condition>` (`<count>` rows, `<pct>%`)
- **Why numeric stats are skipped:** `weather_condition` is a text label (categorical), so mean, median, and standard deviation do not apply—frequency counts and percentages are the right summary.

### Preparation for Week 14 (Visualization)
- Use **histograms and boxplots** for `aqi`, `pm25`, and `pm10` to make skew and IQR outliers visible rather than relying on averages alone.
- Use **line charts over time** (`observation_timestamp_utc`) to see whether spikes cluster around specific hours of the day.
- Use **scatter plots** (`pm25` vs. `temperature_celsius` and `wind_speed_mps`) color-coded by `weather_condition` to visually check relationships before summarizing Week 15 findings.
