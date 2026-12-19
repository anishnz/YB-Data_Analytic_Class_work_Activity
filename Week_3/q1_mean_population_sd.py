"""
MSE 803 Data Analytics - Week 3 - Summary Statistics Exercise
Q1. Mean and POPULATION standard deviation

Question:
    Find the mean and population standard deviation for the data set
    6, 3, 3, 2, 2

What to find:
    1. Mean (mu)
    2. Population standard deviation (sigma) - divide by N

Formulas:
    mu    = sum(x) / N
    sigma = sqrt( sum((x - mu)^2) / N )

Hand-worked calculation (like on the whiteboard):
    Step 1: Sum = 6 + 3 + 3 + 2 + 2 = 16,  N = 5
    Step 2: Mean = 16 / 5 = 3.2
    Step 3: Deviations (x - 3.2):  2.8, -0.2, -0.2, -1.2, -1.2
    Step 4: Squared deviations:    7.84, 0.04, 0.04, 1.44, 1.44
    Step 5: Sum of squares = 10.8
    Step 6: Population variance = 10.8 / 5 = 2.16
    Step 7: Population SD = sqrt(2.16) = 1.47 (approx.)

Algorithm:
    1. Store the data in a list.
    2. Add all values and divide by N to get the mean.
    3. For each value, subtract the mean and square the result.
    4. Add the squares and divide by N (population).
    5. Take the square root to get the standard deviation.
    6. Check the answer with the statistics module (pstdev).
"""
import math
import statistics

data = [6, 3, 3, 2, 2]
n = len(data)

mean = sum(data) / n
squared_dev = [(x - mean) ** 2 for x in data]
pop_variance = sum(squared_dev) / n
pop_sd = math.sqrt(pop_variance)

print("Data:", data)
print("N =", n)
print("Mean =", round(mean, 4))
print("Squared deviations:", [round(s, 2) for s in squared_dev])
print("Sum of squares =", round(sum(squared_dev), 4))
print("Population variance =", round(pop_variance, 4))
print("Population SD =", round(pop_sd, 4))
print("Check with statistics.pstdev =", round(statistics.pstdev(data), 4))

# ---------------- Real output (run on 2026-12-05) ----------------
# Data: [6, 3, 3, 2, 2]
# N = 5
# Mean = 3.2
# Squared deviations: [7.84, 0.04, 0.04, 1.44, 1.44]
# Sum of squares = 10.8
# Population variance = 2.16
# Population SD = 1.4697
# Check with statistics.pstdev = 1.4697
