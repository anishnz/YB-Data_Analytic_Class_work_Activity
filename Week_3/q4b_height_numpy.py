"""
MSE 803 Data Analytics - Week 3 - Summary Statistics Exercise
Q4 (part 2). Height data - mean, variance and SD with NumPy

Question:
    Height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]
    Calculate the mean, variance and standard deviation.
    2. Use NumPy.

What to find:
    Mean, variance and SD using NumPy functions.

Important NumPy note (ddof = "delta degrees of freedom"):
    np.var(x) and np.std(x) divide by N by default (ddof=0) -> POPULATION
    np.var(x, ddof=1) and np.std(x, ddof=1) divide by N - 1  -> SAMPLE
    (pandas .var() and .std() use ddof=1 by default, so be careful.)

Expected answers (same as the basic Python file):
    Mean = 176.1
    Population variance = 54.09, SD = 7.3546
    Sample variance     = 60.10, SD = 7.7524

Algorithm:
    1. Import numpy as np.
    2. Convert the list to a NumPy array.
    3. Use np.mean, np.var and np.std.
    4. Use ddof=1 for the sample versions.
"""
import numpy as np

height = np.array([174, 186, 165, 173, 180, 182, 175, 178, 163, 185])

print("Heights:", height)
print("Mean                (np.mean)          =", round(np.mean(height), 4))
print("Population variance (np.var)           =", round(np.var(height), 4))
print("Population SD       (np.std)           =", round(np.std(height), 4))
print("Sample variance     (np.var, ddof=1)   =", round(np.var(height, ddof=1), 4))
print("Sample SD           (np.std, ddof=1)   =", round(np.std(height, ddof=1), 4))

# ---------------- Real output (run on 2026-12-05) ----------------
# Heights: [174 186 165 173 180 182 175 178 163 185]
# Mean                (np.mean)          = 176.1
# Population variance (np.var)           = 54.09
# Population SD       (np.std)           = 7.3546
# Sample variance     (np.var, ddof=1)   = 60.1
# Sample SD           (np.std, ddof=1)   = 7.7524
