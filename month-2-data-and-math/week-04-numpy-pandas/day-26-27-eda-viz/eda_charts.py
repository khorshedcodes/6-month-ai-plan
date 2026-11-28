# Days 26-27 (Makeup Combo): End-to-End EDA & Matplotlib Visualization
# Write your implementation here once Stage 1 Q&A is complete.
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR/"station_telemetry.csv")

# print(df)
# print(df.isna().sum())
# print(df.duplicated().sum())

df = df.drop_duplicates()
df["pressure_bar"] = df['pressure_bar'].fillna(df['pressure_bar'].median())
df['daily_sales_m3'] = df["daily_sales_m3"].fillna(df["daily_sales_m3"].median())

station_summary = df.groupby("station").agg({
    "daily_sales_m3":"mean",
    "downtime_min":"sum"
}).reset_index()

shift_summary = df.groupby("shift").agg({
    "ambient_temp_c":"mean",
    "downtime_min":"mean"
})

fig,ax = plt.subplots(figsize=(8,5))
ax.bar(station_summary["station"],station_summary["daily_sales_m3"])
ax.set_title("sales_by_station.png")
ax.set_xlabel("Station Name")
ax.set_ylabel("Daily Sale")
fig.tight_layout()
fig.savefig(BASE_DIR/"my_chart.png",dpi=150)
plt.close(fig)

fig,ax = plt.subplots(figsize=(8,5))
ax.hist(df["pressure_bar"],bins=8,edgecolor="black")
ax.set_title("Pressure_distribution.png")
ax.set_label("Pressure Label")
fig.tight_layout()
fig.savefig(BASE_DIR/"my_histogram.png",dpi=150)
plt.close(fig)

fig,ax = plt.subplots(figsize=(8,5))
ax.scatter(df['ambient_temp_c'],df['downtime_min'])
ax.set_title("temp_vs_downtime.png")
ax.set_xlabel("Temparesture")
ax.set_ylabel("Downtime")
fig.tight_layout()
fig.savefig(BASE_DIR/"my_scatter.png",dpi=150)
plt.close(fig)

