"""
MSE 803 Data Analytics – Week 2
Q2 (Slide 5) – A research question you can measure
Topic: Statistics – research question

QUESTION
Do more items mean slower deliveries?
- Theory: bigger orders take longer to pack.
- Prediction: within the same delivery method, orders with more items take longer.

WHAT TO FIND
Whether orders with more items take longer, inside each delivery method.

STEP-BY-STEP ALGORITHM
1. Load the shop orders table.
2. Split the table into groups by delivery method.
3. For each group, sort by item count and print items and delivery days.
4. Calculate the correlation between items and delivery days in each group.
5. Compare the result with the prediction (positive link expected).

HOW TO RUN
    python q02_research_question_items_vs_days.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
for m, g in orders.groupby("method"):
    print(m)
    print(g[["order","items","delivery_days"]].sort_values("items").to_string(index=False))
    print("  correlation(items, days) =", round(g["items"].corr(g["delivery_days"]), 2), "\n")

# ---------------- OUTPUT (real result from running this file) ----------------
# Express
# order  items  delivery_days
#   O06      1              2
#   O02      2              1
#   O08      3              1
#   O04      4              2
#   correlation(items, days) = 0.0 
#
# Standard
# order  items  delivery_days
#   O01      1              4
#   O05      2              5
#   O03      3              3
#   O07      4              4
#   correlation(items, days) = -0.32

# ---------------- EXPLANATION ----------------
# For Express, there is no link at all (r = 0.0). For Standard, the link is negative (r
# ≈ −0.32), which means more items went with slightly shorter delivery. With only four
# orders in each group, these numbers are very weak, so the data does not support the
# theory yet. This is a good lesson: a theory must be tested with enough data.
