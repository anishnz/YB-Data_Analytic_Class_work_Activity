"""
MSE 803 Data Analytics – Week 2
Q14 (Slide 23) – A prediction is a weighted sum (dot product)
Topic: Linear algebra – dot product

QUESTION
Prediction = 5 + 8 × item count + 2 × gift wrap. Predict an order with 3 items and gift
wrap (= 1).

WHAT TO FIND
The predicted value of an order with 3 items and gift wrap.

STEP-BY-STEP ALGORITHM
1. Set intercept = 5 and weights = [8, 2].
2. Set the input vector x = [3, 1].
3. Dot product = 8×3 + 2×1.
4. Prediction = intercept + dot product.

HOW TO RUN
    python q14_dot_product_prediction.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
intercept = 5
weights = np.array([8, 2])      # item count, gift wrap
x = np.array([3, 1])            # 3 items, gift wrap = yes
prediction = intercept + weights @ x   # @ is the dot product
print("Dot product =", weights @ x)
print("Prediction  = $", prediction)

# ---------------- OUTPUT (real result from running this file) ----------------
# Dot product = 26
# Prediction  = $ 31

# ---------------- EXPLANATION ----------------
# The dot product is 8 × 3 + 2 × 1 = 26. Adding the intercept (the starting amount)
# gives $31. This is exactly how linear regression makes a prediction.
