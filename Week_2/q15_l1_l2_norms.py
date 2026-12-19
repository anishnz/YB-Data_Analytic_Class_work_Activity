"""
MSE 803 Data Analytics – Week 2
Q15 (Slide 24) – L1 and L2 norms
Topic: Linear algebra – norms

QUESTION
Find the L1 and L2 norms of the vector from (0, 0) to (3, 4).

WHAT TO FIND
The L1 and L2 norms of the vector (3, 4).

STEP-BY-STEP ALGORITHM
1. Store the vector [3, 4].
2. L1 = |3| + |4|.
3. L2 = square root of (3² + 4²).
4. Use np.linalg.norm with ord=1 and ord=2 to check.

HOW TO RUN
    python q15_l1_l2_norms.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
v = np.array([3, 4])
print("L1 norm =", np.linalg.norm(v, ord=1))   # |3| + |4|
print("L2 norm =", np.linalg.norm(v, ord=2))   # sqrt(3^2 + 4^2)

# ---------------- OUTPUT (real result from running this file) ----------------
# L1 norm = 7.0
# L2 norm = 5.0

# ---------------- EXPLANATION ----------------
# L1 is like walking along city blocks: 3 + 4 = 7. L2 is the straight-line distance: √(9
# + 16) = 5. Both give one number for the "size" of a vector.
