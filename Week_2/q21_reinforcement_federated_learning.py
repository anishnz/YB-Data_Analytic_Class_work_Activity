"""
MSE 803 Data Analytics – Week 2
Q21 (Slide 32) – Reinforcement and federated learning
Topic: Machine learning – RL and federated learning

QUESTION
Explain both ideas with a small example.

WHAT TO FIND
A tiny example of federated averaging and of a reward-based policy.

DATA NOTE
The slide gives no numbers, so these are tiny made-up illustrations of the idea only.

STEP-BY-STEP ALGORITHM
1. Federated: store each shop's model weights and order count.
2. Global weights = weighted average of the shop weights.
3. RL: store the rewards for each action.
4. Find the average reward of each action.
5. Choose the action with the highest average reward (the policy).

HOW TO RUN
    python q21_reinforcement_federated_learning.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
# Federated learning: two shops train locally and only share model weights.
shop_weights = {"Shop A": np.array([0.8, 1.2]), "Shop B": np.array([1.0, 0.6])}
shop_sizes = {"Shop A": 90, "Shop B": 10}
total = sum(shop_sizes.values())
global_w = sum(shop_weights[s] * shop_sizes[s] / total for s in shop_weights)
print("Federated average of weights (weighted by orders):", global_w.round(2))

# Reinforcement learning: try actions, keep the one with the best average reward.
rewards = {"pack now": [-1, -2, -1], "wait and batch": [-3, -2, -4]}   # reward = -delay cost
best = max(rewards, key=lambda a: np.mean(rewards[a]))
print("Average rewards:", {a: np.mean(r) for a, r in rewards.items()})
print("Learned policy: choose →", best)

# ---------------- OUTPUT (real result from running this file) ----------------
# Federated average of weights (weighted by orders): [0.82 1.14]
# Average rewards: {'pack now': np.float64(-1.3333333333333333), 'wait and batch': np.float64(-3.0)}
# Learned policy: choose → pack now

# ---------------- EXPLANATION ----------------
# In federated learning, the raw order data stays in each shop. Only the model weights
# are sent and averaged (here by order count, like Q8). In reinforcement learning, an
# agent tries actions, gets rewards, and learns a policy that gives the best reward.
# Here "pack now" has less delay cost, so it is chosen.
