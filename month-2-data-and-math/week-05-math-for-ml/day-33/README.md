# Day 33: Derivatives, Slopes, Gradients & Gradient Descent

## Topics
- **Loss Function $L(x)$:** Measures how wrong a model is (lower = better!).
- **Derivative / Gradient $f'(x)$:** The **slope** at point $x$ — tells you which direction goes **uphill** and how steep it is.
- **The Gradient Descent Update Rule:**
  $$x_{\text{new}} = x_{\text{old}} - \text{lr} \cdot f'(x_{\text{old}})$$
- **Learning Rate (`lr`):** Step size — too small = painfully slow; too large = overshoots & explodes!

## Files
- `gradient_descent_1d.py` — Pure Python 1D Gradient Descent minimizing $f(x) = (x - 3)^2$ + testing different learning rates.
