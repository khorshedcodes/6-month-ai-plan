# Day 40: End-to-End Production ML Pipeline (`SimpleImputer` + `joblib`)

## Topics
- **Leak-Free Imputation (`SimpleImputer`):**
  - Numeric pipeline: `SimpleImputer(strategy="median")` $\rightarrow$ `StandardScaler()`
  - Categorical pipeline: `SimpleImputer(strategy="most_frequent")` $\rightarrow$ `OneHotEncoder(handle_unknown="ignore")`
- **Nested Pipelines inside `ColumnTransformer`:** Clean, modular, zero data leakage — even when production requests contain missing values (`None` / `np.nan`)!
- **Model Persistence (`joblib`):**
  - Save: `joblib.dump(pipe, "churn_model.joblib")`
  - Load: `loaded_pipe = joblib.load("churn_model.joblib")`

## Files
- `customer_churn.csv` — 36 SaaS customer records with missing values (`monthly_bill`, `tenure_months`, `support_tickets`, `contract_type`, `churn`).
- `churn_pipeline.py` — Your independent end-to-end training, evaluation, saving, and reloading script.
