"""
Milestone 5 (Path B) — Reproducible Segmentation, KPI & Stakeholder Brief Pipeline.

Run order:
    1. python scripts/backfill_history.py
    2. python scripts/analyze_path_b.py
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path("data/processed/makati_air_weather_hourly.csv")
OUTPUT_DIR = Path("output")


def map_time_period(hour: int) -> str:
    if 5 <= hour < 12:
        return "Morning (05–11)"
    if 12 <= hour < 18:
        return "Afternoon (12–17)"
    if 18 <= hour < 22:
        return "Evening (18–21)"
    return "Overnight (22–04)"


def run_path_b_pipeline() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)

    ts_col = next((c for c in df.columns if "time" in c.lower() or "date" in c.lower()), None)
    if ts_col:
        df["timestamp_utc"] = pd.to_datetime(df[ts_col], utc=True, errors="coerce")
        df["hour_mnl"] = (df["timestamp_utc"].dt.hour + 8) % 24
    else:
        df["hour_mnl"] = df.get("hour", 0)

    df["time_period"] = df["hour_mnl"].apply(map_time_period)
    df["wind_regime"] = df["wind_speed_mps"].apply(
        lambda w: "Calm (< 3 m/s)" if w < 3.0 else "Breezy (>= 3 m/s)"
    )

    # 1. Save segmentation tables
    df.groupby("weather_condition", as_index=False).agg(
        n=("aqi", "count"),
        avg_aqi=("aqi", "mean"),
        avg_pm25=("pm25", "mean"),
        avg_pm10=("pm10", "mean"),
        avg_wind=("wind_speed_mps", "mean"),
    ).to_csv(OUTPUT_DIR / "segment_weather.csv", index=False)

    df.groupby("time_period", as_index=False).agg(
        n=("aqi", "count"),
        avg_aqi=("aqi", "mean"),
        avg_pm25=("pm25", "mean"),
        avg_pm10=("pm10", "mean"),
        avg_wind=("wind_speed_mps", "mean"),
    ).to_csv(OUTPUT_DIR / "segment_time_period.csv", index=False)

    df.groupby("wind_regime", as_index=False).agg(
        n=("aqi", "count"),
        avg_aqi=("aqi", "mean"),
        avg_pm25=("pm25", "mean"),
        avg_pm10=("pm10", "mean"),
    ).to_csv(OUTPUT_DIR / "segment_wind_regime.csv", index=False)

    # 2. Save KPI definitions & latest values
    total_rows = len(df)
    # WHO limits are 24-hour values, so compare them with daily averages (UTC days).
    daily = df.groupby(df["timestamp_utc"].astype(str).str[:10])[["pm25", "pm10"]].mean()
    # Count completeness against the hours the window should have, so gaps show up.
    expected = pd.date_range("2026-11-23", "2026-12-23 23:00", freq="h", tz="UTC")
    complete = df.dropna(subset=["aqi", "pm25", "pm10", "wind_speed_mps"])
    valid_rows = int(expected.isin(pd.to_datetime(complete["timestamp_utc"], utc=True)).sum())
    kpi_df = pd.DataFrame(
        [
            {
                "kpi_name": "Elevated PM2.5 Rate (%)",
        "numerator": int((daily["pm25"] > 15).sum()),
        "denominator": len(daily),
        "value": round((daily["pm25"] > 15).mean() * 100, 1),
        "formula": "(days with average pm25 > 15 ug/m3) / (days) * 100",
        "target": "< 20%",
            },
            {
                "kpi_name": "Elevated PM10 Rate (%)",
        "numerator": int((daily["pm10"] > 45).sum()),
        "denominator": len(daily),
        "value": round((daily["pm10"] > 45).mean() * 100, 1),
        "formula": "(days with average pm10 > 45 ug/m3) / (days) * 100",
        "target": "< 20%",
            },
            {
                "kpi_name": "Good AQI Share (%)",
                "numerator": int((df["aqi"] <= 50).sum()),
                "denominator": total_rows,
                "value": round(((df["aqi"] <= 50).sum() / total_rows) * 100, 1) if total_rows else None,
                "formula": "(hours with aqi <= 50) / (total valid hours) * 100",
                "target": ">= 80%",
            },
            {
                "kpi_name": "Low-Wind Share (%)",
                "numerator": int((df["wind_speed_mps"] < 3.0).sum()),
                "denominator": total_rows,
                "value": round(((df["wind_speed_mps"] < 3.0).sum() / total_rows) * 100, 1) if total_rows else None,
                "formula": "(hours with wind_speed_mps < 3.0 m/s) / (total valid hours) * 100",
                "target": "Monitor only",
            },
            {
                "kpi_name": "Data Completeness (%)",
        "numerator": valid_rows,
        "denominator": len(expected),
        "value": round(valid_rows / len(expected) * 100, 1),
        "formula": "(expected hours with aqi, pm25, pm10, wind) / (744 expected hours) * 100",
        "target": ">= 95%",
            },
        ]
    )
    kpi_df.to_csv(OUTPUT_DIR / "kpi_definitions.csv", index=False)

    print(f"Path B pipeline complete. Saved CSV outputs to {OUTPUT_DIR.resolve()} (n={total_rows}).")


if __name__ == "__main__":
    run_path_b_pipeline()