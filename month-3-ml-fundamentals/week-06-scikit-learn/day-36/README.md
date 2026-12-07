# Day 36: Supervised vs Unsupervised ML, Train/Test Split & First Scikit-Learn Model

## Topics
- **Supervised vs Unsupervised Learning:**
  - *Supervised:* Data has labels `y` (Regression = predicting numbers, Classification = predicting categories).
  - *Unsupervised:* No labels `y` (Clustering, grouping similar items).
- **Features (`X`) vs Target (`y`):** `X` is a 2D matrix `(samples, features)`, `y` is a 1D vector `(samples,)`.
- **Train / Test Split (`train_test_split`):** Never evaluate a model on the exact data it memorized!
- **Data Leakage:** Accidentally letting test-set information leak into training (e.g., fitting a scaler/imputer before splitting).
- **The Universal Scikit-Learn 3-Step API:**
  1. `model = LinearRegression()`
  2. `model.fit(X_train, y_train)`
  3. `y_pred = model.predict(X_test)`

## Files
- `housing_data.csv` — 20 apartment records (`sqft`, `bedrooms`, `age_years`, `price_k`).
- `first_sklearn.py` — Your independent first Scikit-Learn script.
