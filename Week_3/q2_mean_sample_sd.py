"""
MSE 803 Data Analytics - Week 3 - Summary Statistics Exercise
Q2. Mean and SAMPLE standard deviation

Question:
    Find the mean and sample standard deviation for the data set
    2, 4, 7, 9, 10

What to find:
    1. Mean (x-bar)
    2. Sample standard deviation (s) - divide by n - 1

Why n - 1?
    A sample usually spreads a little less than the full population.
    Dividing by n - 1 (Bessel's correction) makes the estimate fairer.

Formulas:
    x_bar = sum(x) / n
    s     = sqrt( sum((x - x_bar)^2) / (n - 1) )

Hand-worked calculation:
    Step 1: Sum = 2 + 4 + 7 + 9 + 10 = 32,  n = 5
    Step 2: Mean = 32 / 5 = 6.4
    Step 3: Deviations (x - 6.4):  -4.4, -2.4, 0.6, 2.6, 3.6
    Step 4: Squared deviations:    19.36, 5.76, 0.36, 6.76, 12.96
    Step 5: Sum of squares = 45.2
    Step 6: Sample variance = 45.2 / (5 - 1) = 11.3
    Step 7: Sample SD = sqrt(11.3) = 3.36 (approx.)

Algorithm:
    1. Store the data in a list.
    2. Find the mean.
    3. Square each deviation from the mean and add them.
    4. Divide by n - 1 (sample), then take the square root.
    5. Check the answer with statistics.stdev.
"""
import math
import statistics

data = [2, 4, 7, 9, 10]
n = len(data)

mean = sum(data) / n
squared_dev = [(x - mean) ** 2 for x in data]
sample_variance = sum(squared_dev) / (n - 1)
sample_sd = math.sqrt(sample_variance)

print("Data:", data)
print("n =", n)
print("Mean =", round(mean, 4))
print("Squared deviations:", [round(s, 2) for s in squared_dev])
print("Sum of squares =", round(sum(squared_dev), 4))
print("Sample variance =", round(sample_variance, 4))
print("Sample SD =", round(sample_sd, 4))
print("Check with statistics.stdev =", round(statistics.stdev(data), 4))

# ---------------- Real output (run on 2026-12-05) ----------------
# Data: [2, 4, 7, 9, 10]
# n = 5
# Mean = 6.4
# Squared deviations: [19.36, 5.76, 0.36, 6.76, 12.96]
# Sum of squares = 45.2
# Sample variance = 11.3
# Sample SD = 3.3615
# Check with statistics.stdev = 3.3615
