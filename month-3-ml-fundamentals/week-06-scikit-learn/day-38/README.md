# Day 38: Classification & Logistic Regression

## Topics
- **Binary Classification:** Target `y` is `0` (Normal / Ham) or `1` (Fault / Spam).
- **Why not Linear Regression?** A straight line predicts values like `-0.4` or `+1.8` — meaningless as probabilities!
- **Sigmoid Function:** Squishes any number $(-\infty, +\infty)$ into a clean probability between `0.0` and `1.0`:
  $$\sigma(z) = \frac{1}{1 + e^{-z}}$$
- **`.predict(X)` vs `.predict_proba(X)`:**
  - `.predict(X)` returns hard labels (`0` or `1`) using default threshold `0.5`.
  - `.predict_proba(X)[:, 1]` returns the **probability of class `1`** (e.g., `0.87` = 87% chance of fault!).
- **Threshold Tuning:** Lowering threshold (e.g., `0.3` instead of `0.5`) catches more faults early in safety-critical systems!
- **Metrics:** `accuracy_score`, `confusion_matrix`.

## Files
- `compressor_faults.csv` — 30 CNG compressor readings (`temp_c`, `vibration_mm_s`, `pressure_drop_bar`, `fault`).
- `logistic_faults.py` — Your independent Logistic Regression classifier script.
