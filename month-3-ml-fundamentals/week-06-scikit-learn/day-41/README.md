# Day 41: Model Debugging, Cross-Validation & Hyperparameter Tuning

## Topics
- **Parameters vs Hyperparameters:**
  - *Parameters:* Learned by the model during `.fit()` (`w`, `b`, `coef_`, `intercept_`).
  - *Hyperparameters:* Knobs **you** set BEFORE `.fit()` (e.g., `C` in Logistic Regression, `lr`, `max_iter`).
- **Regularization (`C` in `LogisticRegression`):**
  - Small `C` (e.g., `0.01`): Strong regularization $\rightarrow$ simpler model (fights **overfitting**, can underfit if too small).
  - Large `C` (e.g., `100.0`): Weak regularization $\rightarrow$ complex model (fits training data tighter, can **overfit**).
- **K-Fold Cross-Validation (`cross_val_score`):**
  - Splits training data into `cv=5` folds, trains 5 times, and averages the 5 scores so you don't get fooled by one lucky split!
- **`GridSearchCV` with a `Pipeline`:**
  - Automatically tests every combination of hyperparameters using cross-validation and keeps the best model (`grid.best_params_`, `grid.best_score_`, `grid.best_estimator_`).
  - Double-underscore naming rule for pipelines: `"model__C": [0.01, 0.1, 1.0, 10.0, 100.0]`.

## Files
- `tuning_pipeline.py` — Your independent Cross-Validation & `GridSearchCV` tuning script on Scikit-Learn's real Breast Cancer dataset (569 samples, 30 features).
