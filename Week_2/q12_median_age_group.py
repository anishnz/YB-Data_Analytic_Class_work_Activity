"""
MSE 803 Data Analytics – Week 2
Q12 (Slide 20) – Quick exercise: the median age group
Topic: Statistics – grouped data

QUESTION
U.S. population in 2010: under 18 = 24.0%, 18–44 = 36.6%, 45–64 = 26.4%, 65+ = 13.0%.
Which group contains the median age?

WHAT TO FIND
The age group that contains the median age (U.S. 2010).

STEP-BY-STEP ALGORITHM
1. Put the age groups and percentages in a table, youngest first.
2. Add a running total (cumulative sum) of the percentages.
3. Find the first group where the running total is 50% or more.
4. That group contains the median.

HOW TO RUN
    python q12_median_age_group.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
ages = pd.DataFrame({"group": ["Under 18","18 to 44","45 to 64","65 and over"],
                     "percent": [24.0, 36.6, 26.4, 13.0]})
ages["cumulative"] = ages["percent"].cumsum()
print(ages.to_string(index=False))
median_group = ages.loc[ages["cumulative"] >= 50, "group"].iloc[0]
print("\nMedian age group:", median_group)

# ---------------- OUTPUT (real result from running this file) ----------------
#       group  percent  cumulative
#    Under 18     24.0        24.0
#    18 to 44     36.6        60.6
#    45 to 64     26.4        87.0
# 65 and over     13.0       100.0
#
# Median age group: 18 to 44

# ---------------- EXPLANATION ----------------
# The running total is 24.0% after "Under 18" (not yet 50%). It is 60.6% after "18 to
# 44", which passes 50%. So the median age is in the 18 to 44 group.
