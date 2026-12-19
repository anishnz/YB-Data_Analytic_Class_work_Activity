"""
MSE 803 Data Analytics – Week 2
Q8 (Slide 15) – Aggregation and weighting
Topic: Analysis – aggregation and weighting

QUESTION
Shop A averages $20 over 90 orders. Shop B averages $50 over 10 orders. What is the
overall mean?

WHAT TO FIND
The overall mean of two shops with different order counts.

STEP-BY-STEP ALGORITHM
1. Make a table with each shop's mean value and number of orders.
2. Weighted mean = sum(mean × orders) / total orders.
3. Equal-weight mean = simple mean of the two shop means.
4. Try another weighting (70/30) and compare.

HOW TO RUN
    python q08_weighted_average.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
shops = pd.DataFrame({"shop": ["A","B"], "mean_value": [20, 50], "orders": [90, 10]})
weighted = np.average(shops["mean_value"], weights=shops["orders"])
equal = shops["mean_value"].mean()
print("Mean across all 100 orders (weighted by orders) = $", weighted)
print("Equal weight per shop                         = $", equal)
# try a different weighting, as the slide suggests
print("Example 70/30 weighting                       = $", np.average(shops["mean_value"], weights=[0.7, 0.3]))

# ---------------- OUTPUT (real result from running this file) ----------------
# Mean across all 100 orders (weighted by orders) = $ 23.0
# Equal weight per shop                         = $ 35.0
# Example 70/30 weighting                       = $ 29.0

# ---------------- EXPLANATION ----------------
# Weighting by the number of orders gives $23, because Shop A has most of the orders.
# Giving each shop equal weight gives $35. Both are correct, but they answer different
# questions. Always check group sizes before you combine averages.
