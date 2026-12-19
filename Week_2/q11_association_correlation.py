"""
MSE 803 Data Analytics – Week 2
Q11 (Slide 19) – Association, correlation and causation
Topic: Analysis – association and correlation

QUESTION
(a) Is delivery method associated with lateness? (b) Do item count and order value rise
together?

WHAT TO FIND
(a) Whether method is linked to lateness. (b) The correlation of items and value.

STEP-BY-STEP ALGORITHM
1. Load the orders table.
2. Make a cross table of method against late (with totals).
3. Drop the row with a missing value.
4. Calculate the Pearson correlation of items and value.
5. Explain why association is not causation.

HOW TO RUN
    python q11_association_correlation.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart

known = orders.dropna(subset=["value"])   # orders with a known value

# ---------------- CODE ----------------
print("(a) Method vs late")
print(pd.crosstab(orders["method"], orders["late"], margins=True), "\n")

r = known["items"].corr(known["value"])
print("(b) Correlation items vs value (orders with both values):", round(r, 3), "| n =", len(known))

# ---------------- OUTPUT (real result from running this file) ----------------
# (a) Method vs late
# late      No  Yes  All
# method                
# Express    4    0    4
# Standard   1    3    4
# All        5    3    8 
#
# (b) Correlation items vs value (orders with both values): 0.989 | n = 7

# ---------------- EXPLANATION ----------------
# (a) 3 of 4 standard orders were late and 0 of 4 express orders were late. So method is
# associated with lateness. (b) The correlation is about 0.99, a very strong positive
# straight-line pattern. But neither result proves causation. To test cause, the shop
# must run an experiment, for example by randomly giving orders the old or new packing
# method and then comparing packing times.
