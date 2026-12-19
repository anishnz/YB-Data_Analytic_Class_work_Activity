"""
MSE 803 Data Analytics – Week 2
Q22 (Slide 33) – Evaluating predictions on future data
Topic: Machine learning – evaluation

QUESTION
Baseline MAE is 7 days. Model MAE is 5 days. Does the model beat the baseline? Also show
how a time-ordered split and a median baseline work.

WHAT TO FIND
Whether the model beats the baseline, and a demo of a time-ordered median baseline.

STEP-BY-STEP ALGORITHM
1. Improvement = baseline MAE − model MAE, and as a percentage.
2. Draw a bar chart of the two MAE values.
3. Split the orders in time order: O01–O06 train, O07–O08 test.
4. Baseline prediction = training median delivery days.
5. Calculate the baseline MAE on the test orders.

HOW TO RUN
    python q22_model_evaluation_baseline.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
from sklearn.metrics import mean_absolute_error

baseline_mae, model_mae = 7, 5
print(f"Improvement = {baseline_mae - model_mae} days = {(baseline_mae - model_mae)/baseline_mae:.1%} lower MAE")
plt.bar(["Baseline", "Model"], [baseline_mae, model_mae], color=["grey", "steelblue"])
plt.ylabel("Test MAE (days)"); plt.title("Lower MAE is better"); save_chart("q22_model_evaluation_baseline" + ("" if 1 == 1 else "_1"))

# Demo on the shop table: treat O01–O06 as "earlier" (train) and O07–O08 as "later" (test).
train, test = orders.iloc[:6], orders.iloc[6:]
base_pred = np.full(len(test), train["delivery_days"].median())
print("Training median delivery days:", train["delivery_days"].median())
print("Test actual:", test["delivery_days"].tolist(), "| baseline prediction:", base_pred.tolist())
print("Baseline MAE on test orders:", mean_absolute_error(test["delivery_days"], base_pred))

# ---------------- OUTPUT (real result from running this file) ----------------
# Improvement = 2 days = 28.6% lower MAE
# [chart saved: charts/q22_model_evaluation_baseline.png]
# Training median delivery days: 2.5
# Test actual: [4, 1] | baseline prediction: [2.5, 2.5]
# Baseline MAE on test orders: 1.5

# ---------------- EXPLANATION ----------------
# The model's MAE is 2 days lower (about 28.6% better) than the baseline, so it is
# useful. We split in time order (train on earlier data, test on later data) because
# that is how the model will be used. The demo shows the simplest baseline: always
# predict the training median (2.5 days). Any real model must beat this to be worth
# using.
