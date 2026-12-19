"""
MSE 803 Data Analytics – Week 2
Q24 (Slide 36) – Shop orders: compare and plot
Topic: Analysis and visualisation – class exercise

QUESTION
Compare standard and express orders. Report the count, mean, median and sample standard
deviation of delivery time for each method. Draw a bar chart of mean delivery time.

WHAT TO FIND
Count, mean, median and sample SD of delivery days for each method, plus a bar chart.

STEP-BY-STEP ALGORITHM
1. Check the method on 1, 2, 3 (mean 2, median 2, sample SD 1).
2. Group the orders by method.
3. Calculate count, mean, median and sample SD (std, ddof=1) of delivery days.
4. Draw a bar chart of the mean delivery days.
5. Add dashed lines for the promised days (Express 2, Standard 3).

HOW TO RUN
    python q24_data_visualisation_compare_methods.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
check = pd.Series([1, 2, 3])
print("Check: mean =", check.mean(), "| median =", check.median(), "| sample SD =", check.std())  # std uses ddof=1

summary = (orders.groupby("method")["delivery_days"]
           .agg(count="count", mean="mean", median="median", sample_sd="std")
           .round(2))
print("\nDelivery days by method")
print(summary)

ax = summary["mean"].plot(kind="bar", color=["steelblue", "darkorange"], rot=0,
                          title="Mean delivery time by method")
ax.axhline(2, ls="--", c="steelblue", lw=1, label="Express promise (2 days)")
ax.axhline(3, ls="--", c="darkorange", lw=1, label="Standard promise (3 days)")
ax.set_ylabel("Mean delivery days"); ax.legend(); save_chart("q24_data_visualisation_compare_methods" + ("" if 1 == 1 else "_1"))

# ---------------- OUTPUT (real result from running this file) ----------------
# Check: mean = 2.0 | median = 2.0 | sample SD = 1.0
#
# Delivery days by method
#           count  mean  median  sample_sd
# method                                  
# Express       4   1.5     1.5       0.58
# Standard      4   4.0     4.0       0.82
# [chart saved: charts/q24_data_visualisation_compare_methods.png]

# ---------------- EXPLANATION ----------------
# - The check works: pandas std() uses the sample formula (divide by n − 1), so the SD
# of 1, 2, 3 is 1.
# - Express (n = 4): mean 1.5 days, median 1.5, sample SD 0.58. It is faster than its
# 2-day promise.
# - Standard (n = 4): mean 4.0 days, median 4.0, sample SD 0.82. It is slower than its
# 3-day promise.
# - Standard orders take about 2.5 days longer on average. But each group has only 4
# orders, so we should be careful before making a big claim.
