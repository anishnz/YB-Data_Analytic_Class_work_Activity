"""
MSE 803 Data Analytics – Week 2
Q25 (Slide 37) – Shop orders: interpret a correlation
Topic: Analysis – class exercise

QUESTION
Plot item count against order value and compute the correlation. Report the coefficient
and how many orders had both values.

WHAT TO FIND
The correlation of item count and order value, and how many orders had both values.

STEP-BY-STEP ALGORITHM
1. Drop orders with a missing items or value.
2. Count the rows left.
3. Calculate Pearson r and its p-value with scipy.
4. Draw a scatterplot with order labels and a trend line.
5. Interpret the sign and strength of r.

HOW TO RUN
    python q25_correlation_analysis.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
both = orders.dropna(subset=["items", "value"])
r, p = stats.pearsonr(both["items"], both["value"])
print("Orders with both values:", len(both))
print("Pearson correlation r =", round(r, 3))
print(f"p-value = {p:.5f}")

plt.scatter(both["items"], both["value"])
for _, row in both.iterrows():
    plt.annotate(row["order"], (row["items"], row["value"]), xytext=(4, 4), textcoords="offset points")
m, b = np.polyfit(both["items"], both["value"], 1)
xs = np.linspace(1, 4, 10); plt.plot(xs, m * xs + b, "--")
plt.xlabel("Item count"); plt.ylabel("Order value ($)")
plt.title(f"Items vs value (r = {r:.2f}, n = {len(both)})"); save_chart("q25_correlation_analysis" + ("" if 1 == 1 else "_1"))

# ---------------- OUTPUT (real result from running this file) ----------------
# Orders with both values: 7
# Pearson correlation r = 0.989
# p-value = 0.00003
# [chart saved: charts/q25_correlation_analysis.png]

# ---------------- EXPLANATION ----------------
# - 7 orders had both values (O05 is left out because its value is missing).
# - The correlation is r ≈ 0.99. This is a very strong positive relationship: orders
# with more items tend to cost more.
# - It is not perfect, because item prices differ. For example, the two 4-item orders
# cost $38 and $42, and the two 3-item orders cost $31 and $29.
# - Correlation does not prove cause, and with 7 orders the result can change a lot when
# we add more data.
