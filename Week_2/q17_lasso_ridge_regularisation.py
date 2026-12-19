"""
MSE 803 Data Analytics – Week 2
Q17 (Slide 26) – Regularisation with Lasso and Ridge
Topic: Machine learning – regularisation

QUESTION
Predict delivery time with several inputs. Show that Lasso (L1) can set a weight to
exactly 0, while Ridge (L2) only shrinks weights.

WHAT TO FIND
How Lasso (L1) and Ridge (L2) change the regression weights.

DATA NOTE
The slide mentions "distance", but gives no distance numbers. So I use the shop table
instead: items, value and method (Standard = 1) to predict delivery days. O05 is removed
because its value is missing. With only 7 rows this is a demonstration, not a real
model.

STEP-BY-STEP ALGORITHM
1. Load the orders and drop O05 (missing value).
2. Make is_standard = 1 for Standard, 0 for Express.
3. Scale the inputs (items, value, is_standard) with StandardScaler.
4. Fit Linear Regression, Ridge (alpha=1) and Lasso (alpha=0.3) to predict delivery
   days.
5. Print the weights side by side and look for weights that become 0.

HOW TO RUN
    python q17_lasso_ridge_regularisation.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.preprocessing import StandardScaler

d = orders.dropna(subset=["value"]).copy()
d["is_standard"] = (d["method"] == "Standard").astype(int)
X = StandardScaler().fit_transform(d[["items", "value", "is_standard"]])
y = d["delivery_days"]

coefs = pd.DataFrame({
    "Linear (no penalty)": LinearRegression().fit(X, y).coef_,
    "Ridge (L2, alpha=1)": Ridge(alpha=1.0).fit(X, y).coef_,
    "Lasso (L1, alpha=0.3)": Lasso(alpha=0.3).fit(X, y).coef_,
}, index=["items", "value", "is_standard"]).round(3)
print(coefs)

# ---------------- OUTPUT (real result from running this file) ----------------
#              Linear (no penalty)  Ridge (L2, alpha=1)  Lasso (L1, alpha=0.3)
# items                     -0.492               -0.058                 -0.000
# value                      0.458                0.036                 -0.000
# is_standard                1.061                0.939                  0.772

# ---------------- EXPLANATION ----------------
# Ridge makes all the weights smaller, but keeps all three inputs. Lasso pushes the weak
# inputs (items and value) to exactly 0 and keeps only the strongest one (is_standard).
# This is why Lasso is also used for feature selection. Both penalties help a model
# avoid "fitting the noise" (James et al., 2023).
