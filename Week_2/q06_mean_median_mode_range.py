"""
MSE 803 Data Analytics – Week 2
Q6 (Slide 13) – Mean, median, mode and range
Topic: Analysis – central tendency

QUESTION
Order values are $10, $12, $12, $16, $50. Find the mean, median, mode and range.

WHAT TO FIND
The mean, median, mode and range of $10, $12, $12, $16, $50.

STEP-BY-STEP ALGORITHM
1. Store the five values in a Series.
2. Mean = sum / count.
3. Median = middle value after sorting.
4. Mode = most frequent value.
5. Range = max − min.
6. Compare mean and median to see the effect of the outlier ($50).

HOW TO RUN
    python q06_mean_median_mode_range.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
v = pd.Series([10, 12, 12, 16, 50])
print("Mean   =", v.mean())
print("Median =", v.median())
print("Mode   =", v.mode().tolist())
print("Range  =", v.max() - v.min())

# ---------------- OUTPUT (real result from running this file) ----------------
# Mean   = 20.0
# Median = 12.0
# Mode   = [12]
# Range  = 40

# ---------------- EXPLANATION ----------------
# Mean = $20, median = $12, mode = $12, range = $40. The one large order ($50) pulls the
# mean up, but the median does not move. When data has an outlier, the median is often
# the better "typical" value.
