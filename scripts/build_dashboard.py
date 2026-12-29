"""Redraw dashboard charts from the processed CSV and embed them in the HTML.
Usage (repo root): python scripts/build_dashboard.py [csv] [html]
"""
import base64, io, re, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

CSV = sys.argv[1] if len(sys.argv) > 1 else "data/processed/makati_air_weather_hourly.csv"
HTML = Path(sys.argv[2] if len(sys.argv) > 2 else "dashboard/index.html")
plt.rcParams.update({"font.size": 17, "axes.spines.top": False, "axes.spines.right": False})

df = pd.read_csv(CSV)
t = pd.to_datetime(df.timestamp_utc, utc=True).dt.tz_convert("Asia/Manila")
df["time"], df["hour"] = t.dt.tz_localize(None), t.dt.hour
page = HTML.read_text(encoding="utf-8")

def embed(name, fig):
    # Charts are stored inside the HTML, so the page needs no image files.
    global page
    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", dpi=130)
    plt.close(fig)
    uri = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    page, n = re.subn(rf'(<img id="{name}" src=")[^"]*', lambda m: m[1] + uri, page)
    assert n == 1, name

def lines(name, data, x_label, size):
    fig, ax = plt.subplots(figsize=size)
    ax.plot(data.index, data.pm25, lw=2.5, color="#1d63d8", label="PM2.5")
    ax.plot(data.index, data.pm10, lw=2.5, color="#d9730d", label="PM10")
    ax.set(xlabel=x_label, ylabel="µg/m³", ylim=(0, None))
    ax.legend(frameon=False, ncol=2)
    if name == "hourly":
        ax.set_xticks(range(0, 24, 3), [f"{h:02d}:00" for h in range(0, 24, 3)])
    else:
        fig.autofmt_xdate()
    embed(name, fig)

lines("hourly", df.groupby("hour")[["pm25", "pm10"]].mean(), "Hour of day (Manila time)", (8, 4.8))
lines("trend", df.set_index("time")[["pm25", "pm10"]], "Date (Manila time)", (9, 4.8))

h = df.hour
df["period"] = "Overnight\n22-04"
df.loc[h.between(5, 11), "period"] = "Morning\n05-11"
df.loc[h.between(12, 17), "period"] = "Afternoon\n12-17"
df.loc[h.between(18, 21), "period"] = "Evening\n18-21"
thirds = ["Lower third", "Middle third", "Upper third"]
groups = {
    "weather": (df.weather_condition, ["Clear", "Clouds", "Rain"]),
    "time": (df.period, ["Morning\n05-11", "Afternoon\n12-17", "Evening\n18-21", "Overnight\n22-04"]),
    "temp": (pd.qcut(df.temp_c, 3, labels=thirds).astype(str), thirds),
    "humidity": (pd.qcut(df.humidity_pct, 3, labels=thirds).astype(str), thirds),
    "wind": (df.wind_speed_mps.lt(3).map({True: "Below 3 m/s", False: "3 m/s or more"}), ["Below 3 m/s", "3 m/s or more"]),
}
for name, (key, order) in groups.items():
    mean = df.groupby(key)[["pm25", "pm10"]].mean().reindex(order)
    print(name, mean.round(1).to_dict("index"))
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    for offset, col, label, color in [(-0.2, "pm25", "PM2.5", "#1d63d8"), (0.2, "pm10", "PM10", "#d9730d")]:
        bars = ax.bar([i + offset for i in range(len(order))], mean[col], 0.4, label=label, color=color)
        ax.bar_label(bars, fmt="%.1f", padding=3, fontweight="bold")
    ax.set_xticks(range(len(order)), order)
    ax.set(ylabel="Average (µg/m³)", ylim=(0, 10.5))
    ax.legend(frameon=False, ncol=2)
    embed(name, fig)

# One record per Manila date; the first and last dates are partial days.
days = []
for date, g in df.groupby(df.time.dt.strftime("%Y-%m-%d")):
    days.append({"date": date, "hours": len(g), "aqi": int(g.aqi.max()),
                 "pm25": round(g.pm25.mean(), 1), "pm10": round(g.pm10.mean(), 1),
                 "no2": round(g.no2.mean(), 1), "co": round(g.co.mean()),
                 "elevated": int((g.pm25 > 15).sum()), "good": int((g.aqi <= 50).sum()),
                 "calm": int((g.wind_speed_mps < 3).sum())})
page, n = re.subn(r'(<script id="daily" type="application/json">).*?(</script>)',
                  lambda m: m[1] + pd.Series(days).to_json(orient="values") + m[2], page, flags=re.S)
assert n == 1, "daily"

HTML.write_text(page, encoding="utf-8")
print("Charts updated:", HTML)
