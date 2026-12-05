# Day 34: Linear Regression from Scratch (NumPy + Gradient Descent)

## Topics
- **Prediction (Forward Pass):** $\hat{y} = w \cdot x + b$
- **Error:** $\text{error} = \hat{y} - y$
- **Loss Function (Mean Squared Error — MSE):**
  $$\text{MSE} = \frac{1}{n}\sum (\hat{y} - y)^2$$
- **Gradients (How to adjust $w$ and $b$):**
  - `dw = (2 / n) * np.sum(error * x)`
  - `db = (2 / n) * np.sum(error)`
- **Update Rule:**
  - `w = w - lr * dw`
  - `b = b - lr * db`

## Files
- `linear_regression_scratch.py` — Your independent from-scratch Linear Regression model + loss curve plot.
