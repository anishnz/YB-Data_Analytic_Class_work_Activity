"""
MSE 803 Data Analytics – Week 2
Q16 (Slide 25) – Loss functions and model fitting
Topic: Linear algebra – loss and model fitting

QUESTION
Two orders actually cost $20 and $30. Model 1 predicts $17 and $34. Model 2 predicts $19
and $32. Find the residuals and the MSE (mean squared error) for each. Which is better?

WHAT TO FIND
The residuals and MSE of two candidate models, and which is better.

STEP-BY-STEP ALGORITHM
1. Store the actual values [20, 30].
2. For each model, residual = actual − predicted.
3. MSE = mean of the squared residuals.
4. Pick the model with the lower MSE.

HOW TO RUN
    python q16_loss_function_mse.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
actual = np.array([20, 30])
models = {"First set of weights": np.array([17, 34]),
          "Second set of weights": np.array([19, 32])}
rows = []
for name, pred in models.items():
    resid = actual - pred
    rows.append({"model": name, "predicted": pred.tolist(),
                 "residuals": resid.tolist(), "MSE": np.mean(resid ** 2)})
print(pd.DataFrame(rows).to_string(index=False))

# ---------------- OUTPUT (real result from running this file) ----------------
#                 model predicted residuals  MSE
#  First set of weights  [17, 34]   [3, -4] 12.5
# Second set of weights  [19, 32]   [1, -2]  2.5

# ---------------- EXPLANATION ----------------
# Model 1: residuals +3 and −4, so MSE = (9 + 16) ÷ 2 = 12.5. Model 2: residuals +1 and
# −2, so MSE = (1 + 4) ÷ 2 = 2.5. Lower loss is better, so the second set of weights
# fits better. "Fitting" means searching for the weights that make this loss as small as
# possible.
