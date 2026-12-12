# Day 39: Feature Scaling, Categorical Encoding & Scikit-Learn Pipelines

## Topics
- **Feature Scaling (`StandardScaler`):** Converts numeric columns to Z-scores `(x - mean) / std` so huge numbers (`income = 100,000`) don't drown out small numbers (`years = 3`).
- **Encoding Categories (`OneHotEncoder(handle_unknown="ignore")`):** Turns text categories (`"Full-Time"`, `"Contract"`, `"Self-Employed"`) into 0/1 columns.
- **`ColumnTransformer`:** Applies `StandardScaler` to numeric columns and `OneHotEncoder` to categorical columns in one step.
- **`Pipeline`:** Chains preprocessing + ML model into ONE single object so `pipe.fit(X_train, y_train)` and `pipe.predict(X_test)` **automatically prevent Data Leakage**!

## Files
- `loan_approval.csv` — 30 loan applicant rows (mixed numeric scales + text category + `approved` label).
- `sklearn_pipeline.py` — Your independent production Scikit-Learn Pipeline script.
