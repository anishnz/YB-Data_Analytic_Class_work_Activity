"""
MSE 803 Data Analytics – Week 2
Q13 (Slide 22) – Scalars, vectors, matrices and tensors
Topic: Linear algebra – data shapes

QUESTION
Show each data shape with numbers.

WHAT TO FIND
The number of dimensions and shape of a scalar, vector, matrix and tensor.

STEP-BY-STEP ALGORITHM
1. Create a scalar (one number).
2. Create a vector (value, items, days).
3. Create a matrix (2 orders × 3 measurements).
4. Create a tensor (2 shops × 2 orders × 3 measurements).
5. Print ndim and shape for each one.

HOW TO RUN
    python q13_scalars_vectors_matrices_tensors.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
scalar = np.array(16)                       # one order value
vector = np.array([16, 3, 2])               # value, items, delivery days
matrix = np.array([[16, 3, 2],
                   [38, 4, 2]])             # 2 orders x 3 measurements
tensor = np.array([[[16, 3, 2], [38, 4, 2]],
                   [[12, 1, 4], [29, 3, 1]]])  # 2 shops x 2 orders x 3 measurements
for name, a in [("Scalar", scalar), ("Vector", vector), ("Matrix", matrix), ("Tensor", tensor)]:
    print(f"{name:7s} ndim={a.ndim}  shape={a.shape}")

# ---------------- OUTPUT (real result from running this file) ----------------
# Scalar  ndim=0  shape=()
# Vector  ndim=1  shape=(3,)
# Matrix  ndim=2  shape=(2, 3)
# Tensor  ndim=3  shape=(2, 2, 3)

# ---------------- EXPLANATION ----------------
# A scalar has 0 dimensions, a vector has 1, a matrix has 2 and a tensor has 3 or more
# (Harris et al., 2020). The shape tells you how many numbers are on each axis. The
# second order row and the second shop use values from the shop table as an
# illustration.
