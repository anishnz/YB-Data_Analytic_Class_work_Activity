"""
MSE 803 Data Analytics – Week 2
Q4 (Slide 11) – Check the data before calculating
Topic: Data cleaning – missing values

QUESTION
Order values are $18, $21, blank, $24. What is the average, and how do we report the
blank?

WHAT TO FIND
The average of $18, $21, blank, $24, and how many values are missing.

STEP-BY-STEP ALGORITHM
1. Store the values and use NaN for the blank.
2. Count missing values with isna().sum().
3. Calculate the mean (pandas skips NaN automatically).
4. Report the mean and the number of missing values together.

HOW TO RUN
    python q04_data_cleaning_missing_value.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
vals = pd.Series([18, 21, np.nan, 24])
print("Missing values:", vals.isna().sum(), "of", len(vals))
print("Mean of the observed values: $", vals.mean())

# ---------------- OUTPUT (real result from running this file) ----------------
# Missing values: 1 of 4
# Mean of the observed values: $ 21.0

# ---------------- EXPLANATION ----------------
# pandas skips NaN when it takes a mean, so the answer is ($18 + $21 + $24) ÷ 3 = $21.
# We must also report that 1 of 4 values is missing. This way, another person can repeat
# our work and knows the result uses only 3 values.
