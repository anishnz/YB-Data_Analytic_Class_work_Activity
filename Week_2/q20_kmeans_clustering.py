"""
MSE 803 Data Analytics – Week 2
Q20 (Slide 31) – Unsupervised learning: group similar orders
Topic: Machine learning – unsupervised learning

QUESTION
Group orders with similar item counts and values, without using any labels.

WHAT TO FIND
Groups of similar orders based on items and value, with no labels.

STEP-BY-STEP ALGORITHM
1. Load the orders and drop the row with a missing value.
2. Scale items and value.
3. Run K-means with 2 clusters.
4. Print each order with its cluster number.
5. Print the mean items and value of each cluster.

HOW TO RUN
    python q20_kmeans_clustering.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart

from sklearn.preprocessing import StandardScaler

# ---------------- CODE ----------------
from sklearn.cluster import KMeans

u = orders.dropna(subset=["value"]).copy()
Xu = StandardScaler().fit_transform(u[["items", "value"]])
u["cluster"] = KMeans(n_clusters=2, n_init=10, random_state=0).fit_predict(Xu)
print(u[["order", "items", "value", "cluster"]].sort_values("cluster").to_string(index=False))
print("\nCluster means:\n", u.groupby("cluster")[["items", "value"]].mean().round(1))

# ---------------- OUTPUT (real result from running this file) ----------------
# order  items  value  cluster
#   O04      4   38.0        0
#   O03      3   31.0        0
#   O08      3   29.0        0
#   O07      4   42.0        0
#   O01      1   12.0        1
#   O02      2   23.0        1
#   O06      1   15.0        1
#
# Cluster means:
#           items  value
# cluster              
# 0          3.5   35.0
# 1          1.3   16.7

# ---------------- EXPLANATION ----------------
# K-means found two groups on its own: small, cheap orders (1–2 items, about $17) and
# larger, dearer orders (3–4 items, about $35). We never told it the answer. That is
# unsupervised learning. Semi-supervised learning would add a few labelled rows (for
# example, staff-labelled damaged orders) to many unlabelled ones; the slide gives no
# such labels, so it is described here only.
