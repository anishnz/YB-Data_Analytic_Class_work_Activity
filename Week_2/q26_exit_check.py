"""
MSE 803 Data Analytics – Week 2
Q26 (Slide 38) – Exit check
Topic: Exit check – class exercise

QUESTION
A teammate says, "Standard orders took longer, so the delivery method caused every delay." You have delivery times, item counts and delivery methods. What would you do next?
1. Choose a summary to compare methods.
2. Write one order as a feature vector.
3. Name one other explanation for a delay.
4. Give an example of a prediction you could test.

WHAT TO FIND
A summary to compare methods, a feature vector, another cause of delay and a testable
prediction.

STEP-BY-STEP ALGORITHM
1. Group by method: median days, mean days and % late.
2. Write order O07 as [is_standard, items, value].
3. Check if item count differs by method (a possible other cause).
4. Within Standard orders, compute the correlation of items and days.
5. Answer the teammate: association is not proof of cause.

HOW TO RUN
    python q26_exit_check.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
# 1. Summary to compare methods: median (and mean) delivery days, plus % late
print("1) Compare methods")
print(orders.groupby("method").agg(median_days=("delivery_days", "median"),
                                    mean_days=("delivery_days", "mean"),
                                    pct_late=("late", lambda s: (s == "Yes").mean() * 100)))

# 2. One order as a feature vector: O07 = [is_standard, items, value]
o7 = orders.set_index("order").loc["O07"]
vec = np.array([int(o7["method"] == "Standard"), o7["items"], o7["value"]])
print("\n2) O07 as a feature vector [is_standard, items, value] =", vec)

# 3. Another explanation: check whether item count differs by method (a possible confounder)
print("\n3) Mean items by method:")
print(orders.groupby("method")["items"].mean())

# 4. A testable prediction: within Standard orders, do more items mean more days?
std = orders[orders["method"] == "Standard"]
print("\n4) Standard orders, items vs days r =", round(std["items"].corr(std["delivery_days"]), 2))

# ---------------- OUTPUT (real result from running this file) ----------------
# 1) Compare methods
#           median_days  mean_days  pct_late
# method                                    
# Express           1.5        1.5       0.0
# Standard          4.0        4.0      75.0
#
# 2) O07 as a feature vector [is_standard, items, value] = [ 1.  4. 42.]
#
# 3) Mean items by method:
# method
# Express     2.5
# Standard    2.5
# Name: items, dtype: float64
#
# 4) Standard orders, items vs days r = -0.32

# ---------------- EXPLANATION ----------------
# 1. Summary: Use the median delivery days and the % late for each method. Standard:
# median 4 days, 75% late. Express: median 1.5 days, 0% late.
# 2. Feature vector: O07 = [1, 4, 42] (standard, 4 items, $42).
# 3. Other explanation: Delays can come from other things, such as the courier, the
# delivery distance, the day of the week, or stock not being ready. Item count is not
# the cause here: both methods average 2.5 items. Also, "every delay" is too strong,
# because standard order O03 was on time.
# 4. Testable prediction: "Within standard orders, orders with more items take longer to
# arrive." Our small data does not support this (r ≈ −0.32). A better test is an
# experiment: randomly send similar orders by standard or express and compare delivery
# days.
#
# Answer to the teammate: Method is associated with delay, but this data alone cannot
# prove it caused every delay.
