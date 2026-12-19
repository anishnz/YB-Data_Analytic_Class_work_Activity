"""
MSE 803 Data Analytics – Week 2
Q18 (Slide 27) – Support vector machine (SVM)
Topic: Machine learning – support vector machine

QUESTION
Classify orders as on time or late using a boundary with a wide margin.

WHAT TO FIND
A boundary that separates late and on-time orders, and a prediction for a new order.

DATA NOTE
The slide's toy chart uses "distance", but gives no numbers. As a demonstration, I use
two shop columns: is_standard and items.

STEP-BY-STEP ALGORITHM
1. Load the orders and make is_standard.
2. Feature vector X = [is_standard, items]; target y = 1 if late, else 0.
3. Fit a linear SVM (C = 10).
4. Print the training accuracy and the support vectors.
5. Predict a new Standard order with 2 items.

HOW TO RUN
    python q18_svm_classification.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
from sklearn.svm import SVC

o = orders.copy()
o["is_standard"] = (o["method"] == "Standard").astype(int)
Xs = o[["is_standard", "items"]].values
ys = (o["late"] == "Yes").astype(int).values

svm = SVC(kernel="linear", C=10).fit(Xs, ys)
print("Training accuracy:", svm.score(Xs, ys))
print("Support vectors (the closest points):\n", svm.support_vectors_)
new_order = [[1, 2]]   # a Standard order with 2 items
print("New Standard order with 2 items → late?", bool(svm.predict(new_order)[0]))

# ---------------- OUTPUT (real result from running this file) ----------------
# Training accuracy: 0.875
# Support vectors (the closest points):
#  [[1. 3.]
#  [0. 4.]
#  [0. 1.]
#  [1. 1.]
#  [1. 2.]
#  [1. 4.]]
# New Standard order with 2 items → late? True

# ---------------- EXPLANATION ----------------
# Each order becomes a feature vector, for example [1, 2] = standard with 2 items. The
# SVM finds a line that separates late and on-time orders with the widest gap. Only the
# closest points (the support vectors) decide where the line goes. The model gets 7 of 8
# right: O03 is a standard order that was on time, so no straight line can separate the
# groups perfectly.
