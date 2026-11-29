# Day 28: Week 4 Closed-Book EDA Challenge
# Write your independent solution here once Part 2 begins.
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

deliveries_df = pd.read_csv(BASE_DIR/"deliveries.csv")
drivers_df = pd.read_csv(BASE_DIR/"drivers.csv")

deliveries_df = deliveries_df.drop_duplicates()
deliveries_df['city']=deliveries_df['city'].str.strip().str.title()
deliveries_df['distance_km'] = pd.to_numeric(deliveries_df["distance_km"],errors="coerce")
deliveries_df = deliveries_df.dropna(subset=["distance_km"])
deliveries_df['delivery_time_min'] = deliveries_df['delivery_time_min'].fillna(deliveries_df['delivery_time_min'].mean())

left_merge = pd.merge(drivers_df,deliveries_df,on="driver_id",how="left")

df = pd.merge(drivers_df,deliveries_df, on="driver_id",how="inner")
df['speed_kmh'] = df['distance_km']/(df["delivery_time_min"]/60)
city_summary = df.groupby("city").agg({
    "distance_km":"sum",
    "delivery_time_min":"mean",
    "delivery_id":"count"
}).reset_index()
city_summary= city_summary.sort_values(by="distance_km",ascending=False)

fig,ax = plt.subplots(figsize=(8,5))
ax.bar(df['city'],df['distance_km'])
ax.set_title("City Distance")
ax.set_xlabel("City")
ax.set_ylabel("Distance")
fig.tight_layout()
fig.savefig(BASE_DIR/"city_distance.png",dpi=150)
plt.close(fig)