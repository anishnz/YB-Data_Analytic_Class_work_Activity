"""
MSE 803 Data Analytics – Week 2
Q23 (Slide 35) – Shop orders: inspect and clean
Topic: Data cleaning – class exercise

QUESTION
Create a DataFrame from the order table. Show the first five rows. Check the column
types, count missing values and explain how you will handle them. Use the seven known
values for a first summary and report the missing value.

WHAT TO FIND
The first five rows, column types, missing values, and a summary of the 7 known order
values.

STEP-BY-STEP ALGORITHM
1. Create the DataFrame from the order table.
2. Show the first five rows with head().
3. Check the column types with dtypes.
4. Count missing values per column with isna().sum().
5. Show the row that has a missing value (O05).
6. Summarise value with describe() (NaN is skipped, so it uses 7 values).
7. Report: 7 known, 1 missing. Keep the row; do not fill in the value.

HOW TO RUN
    python q23_data_cleaning_inspect.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
print("Step 2 – first five rows")
print(orders.head(), "\n")

print("Step 3 – column types")
print(orders.dtypes, "\n")

print("Step 4 – missing values per column")
print(orders.isna().sum(), "\n")
print("Row with a missing value:")
print(orders[orders.isna().any(axis=1)], "\n")

print("Step 5 – summary of order value (known values only)")
print(orders["value"].describe().round(2))
print(f"\nReport: {orders['value'].notna().sum()} known values, "
      f"{orders['value'].isna().sum()} missing (order O05).")

# ---------------- OUTPUT (real result from running this file) ----------------
# Step 2 – first five rows
#   order    method  items  value  delivery_days     rating late
# 0   O01  Standard      1   12.0              4       Fair  Yes
# 1   O02   Express      2   23.0              1  Excellent   No
# 2   O03  Standard      3   31.0              3       Good   No
# 3   O04   Express      4   38.0              2       Good   No
# 4   O05  Standard      2    NaN              5       Poor  Yes 
#
# Step 3 – column types
# order                str
# method               str
# items              int64
# value            float64
# delivery_days      int64
# rating               str
# late                 str
# dtype: object 
#
# Step 4 – missing values per column
# order            0
# method           0
# items            0
# value            1
# delivery_days    0
# rating           0
# late             0
# dtype: int64 
#
# Row with a missing value:
#   order    method  items  value  delivery_days rating late
# 4   O05  Standard      2    NaN              5   Poor  Yes 
#
# Step 5 – summary of order value (known values only)
# count     7.00
# mean     27.14
# std      11.19
# min      12.00
# 25%      19.00
# 50%      29.00
# 75%      34.50
# max      42.00
# Name: value, dtype: float64
#
# Report: 7 known values, 1 missing (order O05).

# ---------------- EXPLANATION ----------------
# - The table has 8 rows and 7 columns. items, delivery_days are whole numbers (int64).
# value is float64 because NaN is stored as a decimal number. The text columns are
# strings.
# - There is 1 missing value: the order value of O05.
# - How I will handle it: I will keep the row and leave the value as NaN. pandas skips
# NaN in mean(), median() and std(), so the value summary uses the 7 known values (mean
# ≈ $27.14, median = $29). O05 still counts in delivery-time and lateness analysis,
# because those columns are complete.
# - I do not fill it in with the mean, because that would invent data and make the
# spread look smaller. I report it clearly: "7 of 8 values known; O05 is missing."
