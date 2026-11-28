# Days 26–27 (Makeup Combo): Matplotlib Visualization & End-to-End EDA

## Topics
- **Matplotlib Core Pattern:** `fig, ax = plt.subplots()`, labels, titles, `plt.tight_layout()`, `plt.savefig(...)`, `plt.close()`
- **3 Essential Charts:**
  - **Bar Chart** (`ax.bar`) — comparing categories (e.g., total sales per station)
  - **Histogram** (`ax.hist`) — distribution of one numeric column (e.g., pressure readings)
  - **Scatter Plot** (`ax.scatter`) — relationship between two numeric columns (e.g., temperature vs downtime)
- **End-to-End EDA Workflow:** Inspect -> Clean -> Aggregate -> Visualize -> Interpret

## Files
- `station_telemetry.csv` — 25-row CNG station operations dataset (with minor dirty data to clean first).
- `eda_charts.py` — Your independent EDA + Matplotlib script.
