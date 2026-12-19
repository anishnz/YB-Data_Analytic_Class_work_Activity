"""
MSE 803 Data Analytics – Week 2
Q5 (Slide 12) – Ratios, proportions and rates
Topic: Statistics – ratios, proportions and rates

QUESTION
Over four days there were 6 late and 14 on-time orders. Find the ratio, the percentage
late and the rate per day.

WHAT TO FIND
The ratio, percentage late and late deliveries per day (6 late, 14 on time, 4 days).

STEP-BY-STEP ALGORITHM
1. Set late = 6, on_time = 14, days = 4.
2. Ratio = late : on_time, then simplify with the greatest common divisor.
3. Proportion = late / (late + on_time), then show as a percentage.
4. Rate = late / days.

HOW TO RUN
    python q05_ratios_proportions_rates.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
from math import gcd
late, on_time, days = 6, 14, 4
g = gcd(late, on_time)
print(f"Ratio late : on time = {late}:{on_time}  (simplified {late//g}:{on_time//g})")
print(f"Proportion late = {late}/{late+on_time} = {late/(late+on_time):.2f} = {late/(late+on_time):.0%}")
print(f"Rate = {late} late / {days} days = {late/days} late deliveries per day")

# ---------------- OUTPUT (real result from running this file) ----------------
# Ratio late : on time = 6:14  (simplified 3:7)
# Proportion late = 6/20 = 0.30 = 30%
# Rate = 6 late / 4 days = 1.5 late deliveries per day

# ---------------- EXPLANATION ----------------
# A ratio compares two parts (6:14, or 3:7). A proportion compares a part with the whole
# (6 out of 20 = 30%). A rate compares events with time (1.5 late deliveries per day).
