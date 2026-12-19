"""
MSE 803 Data Analytics – Week 2
Q19 (Slides 29–30) – What does a model learn? Supervised learning
Topic: Machine learning – supervised learning

QUESTION
Write the task, experience and performance measure. Then set up the same inputs for a
classification target and a regression target.

WHAT TO FIND
The task, experience and performance, and the inputs and targets for classification and
regression.

STEP-BY-STEP ALGORITHM
1. Write the task (T), experience (E) and performance (P).
2. Load the orders and drop the row with a missing value.
3. Build the input table X = items, value, is_standard.
4. Classification target = late (category).
5. Regression target = delivery days (number).

HOW TO RUN
    python q19_supervised_learning_setup.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
spec = {"Task (T)": "Predict delivery time in days",
        "Experience (E)": "Past orders with recorded delivery times",
        "Performance (P)": "Mean absolute error (MAE) on later orders"}
for k, v in spec.items():
    print(f"{k:16s}: {v}")

sup = orders.dropna(subset=["value"]).copy()
sup["is_standard"] = (sup["method"] == "Standard").astype(int)
X = sup[["items", "value", "is_standard"]]
y_class = sup["late"]            # classification: a category
y_reg = sup["delivery_days"]     # regression: a number
print("\nInputs X:\n", X.to_string())
print("\nClassification target:", y_class.tolist())
print("Regression target    :", y_reg.tolist())

# ---------------- OUTPUT (real result from running this file) ----------------
# Task (T)        : Predict delivery time in days
# Experience (E)  : Past orders with recorded delivery times
# Performance (P) : Mean absolute error (MAE) on later orders
#
# Inputs X:
#     items  value  is_standard
# 0      1   12.0            1
# 1      2   23.0            0
# 2      3   31.0            1
# 3      4   38.0            0
# 5      1   15.0            0
# 6      4   42.0            1
# 7      3   29.0            0
#
# Classification target: ['Yes', 'No', 'No', 'No', 'No', 'Yes', 'No']
# Regression target    : [4, 1, 3, 2, 2, 4, 1]

# ---------------- EXPLANATION ----------------
# A model learns when its performance (P) on a task (T) gets better with experience (E).
# In supervised learning, each row has a known answer. If the answer is a category
# (late: Yes/No), it is classification. If the answer is a number (days), it is
# regression. The inputs can be the same for both.
