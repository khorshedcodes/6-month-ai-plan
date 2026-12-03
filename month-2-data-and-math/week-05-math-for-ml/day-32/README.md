# Day 32: Matrices, Matrix Multiplication (`@`) & Linear Transformations

## Topics
- **Matrix as a Dataset:** Shape `(samples, features)` — e.g. `(4, 3)` = 4 records, 3 features each
- **Shape Compatibility Rule:** `(A, B) @ (B, C) -> (A, C)` (inner numbers MUST match!)
- **Transpose (`.T`):** Flips `(rows, cols)` $\rightarrow$ `(cols, rows)`
- **Neural Network / Linear Model Core Formula:**
  $$\hat{y} = X @ W + b$$

## Files
- `matrices_ml.py` — Pure Python matrix-vector multiplication + NumPy `@` linear layer predictions.
