# Day 24: Data Cleaning in Pandas

## Topics
- Detecting & handling missing values: `.isna()`, `.isna().sum()`, `.dropna()`, `.fillna()`
- Detecting & removing duplicates: `.duplicated()`, `.drop_duplicates()`
- Fixing data types: `.astype()`, `pd.to_numeric(..., errors="coerce")`
- String cleanup: `.str.strip()`, `.str.lower()`, `.str.title()`

## Files
- `messy_sensors.csv` — Dirty CNG station compressor sensor logs with missing values, duplicates, corrupt strings, and messy casing.
- `data_cleaning.py` — Your independent implementation script.
