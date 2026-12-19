"""
MSE 803 Data Analytics – Week 2
Q3 (Slides 6–7) – Types of variables
Topic: Statistics – types of variables

QUESTION
Name the type of each column.

WHAT TO FIND
The type of each column (nominal, ordinal, binary, discrete, continuous, identifier).

STEP-BY-STEP ALGORITHM
1. Copy the orders table.
2. Convert method to a category (nominal).
3. Convert rating to an ordered category: Poor < Fair < Good < Excellent (ordinal).
4. Convert late to True/False (binary).
5. Build a table that lists each column, its type and its pandas dtype.
6. Find the median rating (allowed because rating is ordinal).

HOW TO RUN
    python q03_variable_types.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
typed = orders.copy()
typed["method"] = typed["method"].astype("category")                       # nominal
typed["rating"] = pd.Categorical(typed["rating"],
                   categories=["Poor","Fair","Good","Excellent"], ordered=True)  # ordinal
typed["late"] = typed["late"].map({"Yes": True, "No": False})              # binary

var_types = pd.DataFrame({
    "column": ["order","method","items","value","delivery_days","rating","late"],
    "type":   ["Identifier","Categorical – nominal","Numerical – discrete",
               "Numerical – continuous (money)","Numerical – discrete (whole days)",
               "Categorical – ordinal","Categorical – binary"],
    "pandas dtype": [str(typed[c].dtype) for c in
                     ["order","method","items","value","delivery_days","rating","late"]],
})
print(var_types.to_string(index=False))
print("\nMedian rating (ordinal data can have a median):",
      typed["rating"].sort_values().iloc[len(typed)//2 - 1])

# ---------------- OUTPUT (real result from running this file) ----------------
#        column                              type pandas dtype
#         order                        Identifier          str
#        method             Categorical – nominal     category
#         items              Numerical – discrete        int64
#         value    Numerical – continuous (money)      float64
# delivery_days Numerical – discrete (whole days)        int64
#        rating             Categorical – ordinal     category
#          late              Categorical – binary         bool
#
# Median rating (ordinal data can have a median): Good

# ---------------- EXPLANATION ----------------
# Method only names groups, so it is nominal. Rating has a natural order, so it is
# ordinal, and a "middle" (median) rating makes sense. Here the median rating is Good.
# Late has only two values, so it is binary. Items and delivery days are counts
# (discrete). Order ID is an identifier; we use it to match records, never to calculate.
