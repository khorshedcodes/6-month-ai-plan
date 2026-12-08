# Day 37: Regression Evaluation Metrics (MAE, MSE, RMSE, R²)

## Topics
- **MAE (Mean Absolute Error):** Average absolute mistake in original units. Easy to explain; treats all errors equally.
- **MSE (Mean Squared Error):** Average squared mistake. Punishes big errors heavily, but in squared units.
- **RMSE (Root Mean Squared Error):** $\sqrt{\text{MSE}}$. Back in original units, **and** still punishes big outlier mistakes harder than MAE!
- **$R^2$ Score (Coefficient of Determination):** How much of the variance in `y` your model explains (`1.0` = perfect, `0.0` = no better than guessing the average, `< 0` = worse than guessing the average!).
- **Baseline Comparison:** Always compare your model against a simple baseline (e.g., 1 feature vs all features).

## Files
- `energy_usage.csv` — 25 days of CNG station compressor energy usage (`operating_hours`, `ambient_temp_c`, `gas_compressed_m3`, `energy_kwh`).
- `regression_metrics.py` — Your independent Scikit-Learn model comparison & evaluation script.
