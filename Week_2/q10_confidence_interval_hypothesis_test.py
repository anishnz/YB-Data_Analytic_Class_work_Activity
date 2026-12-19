"""
MSE 803 Data Analytics – Week 2
Q10 (Slides 17–18) – Descriptive vs inferential; confidence interval and hypothesis test
Topic: Inferential statistics

QUESTION
A sample of 60 orders averaged $24. The slide gives a margin of error of $3. Find the
95% confidence interval, and test the manager's claim that the true average is $30.

WHAT TO FIND
The 95% confidence interval and whether the claim of $30 is rejected.

DATA NOTE
the slide gives the margin of error ($3) as an example value. It does not give the 60
raw values, so we start from the summary numbers.

STEP-BY-STEP ALGORITHM
1. Set n = 60, sample mean = 24, margin of error = 3 (from the slide).
2. CI = mean − margin to mean + margin.
3. Standard error = margin / 1.96.
4. z = (sample mean − 30) / standard error.
5. p-value = 2 × area in one tail of the normal curve beyond |z|.
6. If p < 0.05 (or 30 is outside the CI), reject the claim.

HOW TO RUN
    python q10_confidence_interval_hypothesis_test.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
n, sample_mean, margin = 60, 24, 3
ci = (sample_mean - margin, sample_mean + margin)
se = margin / 1.96
claim = 30
z = (sample_mean - claim) / se
p = 2 * stats.norm.sf(abs(z))
print("Descriptive: these", n, "orders averaged $", sample_mean)
print("95%% CI = $%d to $%d" % ci)
print("Standard error ≈ $%.2f" % se)
print("z = %.2f, two-sided p-value = %.5f" % (z, p))
print("Is $30 inside the CI?", ci[0] <= claim <= ci[1])

# ---------------- OUTPUT (real result from running this file) ----------------
# Descriptive: these 60 orders averaged $ 24
# 95% CI = $21 to $27
# Standard error ≈ $1.53
# z = -3.92, two-sided p-value = 0.00009
# Is $30 inside the CI? False

# ---------------- EXPLANATION ----------------
# Descriptive: "these 60 orders averaged $24". Inferential: "we estimate the January
# average is about $24, and the 95% CI is $21 to $27". The claim of $30 is outside the
# interval. The z score is about −3.9 and p ≈ 0.0001, which is far below 0.05. So we
# reject the claim at the 5% level. This matches the rule: if a value is outside the 95%
# CI, the two-sided test at 5% rejects it.
