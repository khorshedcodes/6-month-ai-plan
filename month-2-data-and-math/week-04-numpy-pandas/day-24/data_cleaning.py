# Day 24: Data Cleaning in Pandas
# Handling missing values, duplicates, type conversions, and messy strings.
# Write your implementation here once Stage 1 Q&A is complete.
from pathlib import Path
import pandas as pd

DIR = Path(__file__).resolve().parent

df =pd.read_csv(DIR/"messy_sensors.csv")

print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print(df.duplicated().sum())

df = df.drop_duplicates()
df['station'] = df['station'].str.strip().str.title()
df["status"] = df['status'].str.strip().str.lower()
df['pressure_bar']= pd.to_numeric(df['pressure_bar'],errors="coerce")
temp_median = df['temp_c'].median()
df['temp_c']=df['temp_c'].fillna(temp_median)
df = df.dropna(subset=["pressure_bar"])

print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print(df['pressure_bar'].mean())
print(df['temp_c'].mean())