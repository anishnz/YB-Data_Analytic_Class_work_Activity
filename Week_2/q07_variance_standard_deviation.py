"""
MSE 803 Data Analytics – Week 2
Q7 (Slide 14) – Variance and standard deviation
Topic: Analysis – spread

QUESTION
For $10, $20 and $30, find the population variance and standard deviation.

WHAT TO FIND
The population variance and standard deviation of $10, $20, $30.

STEP-BY-STEP ALGORITHM
1. Store the values in a NumPy array.
2. Find the mean.
3. Subtract the mean from each value and square the result.
4. Population variance = average of the squared deviations (ddof=0).
5. Standard deviation = square root of the variance.
6. Also show the sample version (ddof=1) for comparison.

HOW TO RUN
    python q07_variance_standard_deviation.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
x = np.array([10, 20, 30])
mean = x.mean()
sq_dev = (x - mean) ** 2
print("Mean =", mean)
print("Squared deviations =", sq_dev)
print("Population variance (ddof=0) =", round(x.var(ddof=0), 1), "dollars²")
print("Population SD       (ddof=0) =", round(x.std(ddof=0), 1), "dollars")
print("For comparison, sample variance (ddof=1) =", x.var(ddof=1), "and sample SD =", x.std(ddof=1))

# ---------------- OUTPUT (real result from running this file) ----------------
# Mean = 20.0
# Squared deviations = [100.   0. 100.]
# Population variance (ddof=0) = 66.7 dollars²
# Population SD       (ddof=0) = 8.2 dollars
# For comparison, sample variance (ddof=1) = 100.0 and sample SD = 10.0

# ---------------- EXPLANATION ----------------
# The variance is (100 + 0 + 100) ÷ 3 ≈ 66.7 dollars². The SD is √66.7 ≈ $8.2, which is
# back in dollars. Note: ddof=0 divides by n (population). ddof=1 divides by n − 1
# (sample). pandas uses ddof=1 by default, so always check which one you need.
