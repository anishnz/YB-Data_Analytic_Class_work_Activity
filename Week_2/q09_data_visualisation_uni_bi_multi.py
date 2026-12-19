"""
MSE 803 Data Analytics – Week 2
Q9 (Slide 16) – One, two or several variables
Topic: Data visualisation

QUESTION
Show a univariate, a bivariate and a multivariate view of the shop orders.

WHAT TO FIND
Univariate, bivariate and multivariate views of the shop orders.

STEP-BY-STEP ALGORITHM
1. Load the orders and keep rows with a known value for the scatterplots.
2. Chart 1 (univariate): histogram of delivery days.
3. Chart 2 (bivariate): scatterplot of items vs value.
4. Chart 3 (multivariate): same scatterplot, with a different marker for each method.
5. Save the figure as a PNG in the charts folder.

HOW TO RUN
    python q09_data_visualisation_uni_bi_multi.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
known = orders.dropna(subset=["value"])
fig, ax = plt.subplots(1, 3, figsize=(14, 4))

ax[0].hist(orders["delivery_days"], bins=range(1, 7), edgecolor="black", align="left")
ax[0].set(title="Univariate: delivery days", xlabel="Days", ylabel="Orders")

ax[1].scatter(known["items"], known["value"])
ax[1].set(title="Bivariate: items vs value", xlabel="Items", ylabel="Value ($)")

for m, mk in [("Standard", "o"), ("Express", "s")]:
    g = known[known["method"] == m]
    ax[2].scatter(g["items"], g["value"], marker=mk, label=m, s=60)
ax[2].set(title="Multivariate: items, value, method", xlabel="Items", ylabel="Value ($)")
ax[2].legend()
plt.tight_layout(); save_chart("q09_data_visualisation_uni_bi_multi" + ("" if 1 == 1 else "_1"))

# ---------------- OUTPUT (real result from running this file) ----------------
# [chart saved: charts/q09_data_visualisation_uni_bi_multi.png]

# ---------------- EXPLANATION ----------------
# The histogram looks at one variable (delivery days). The scatterplot looks at two
# (items and value). The third chart adds a third variable (method) with different
# marker shapes. More variables give more context, but the chart becomes harder to read.
