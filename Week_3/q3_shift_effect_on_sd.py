"""
MSE 803 Data Analytics - Week 3 - Summary Statistics Exercise
Q3. Effect of adding a constant on the population standard deviation

Question:
    Consider the small population: 1, 2, 1.
    If each number is increased by 4, how will the population
    standard deviation change?

What to find:
    1. Population SD of 1, 2, 1
    2. Population SD of 5, 6, 5 (each value + 4)
    3. Compare the two

Key idea:
    Adding the same number to every value moves the whole data set,
    but it does not change the distance between the values.
    So the mean goes up by 4, but the SD stays the SAME.

Hand-worked calculation:
    Original 1, 2, 1:
        Mean = 4 / 3 = 1.333
        Deviations: -0.333, 0.667, -0.333
        Squares:     0.111, 0.444, 0.111  -> sum = 0.667
        Variance = 0.667 / 3 = 0.222
        SD = sqrt(0.222) = 0.471
    New 5, 6, 5:
        Mean = 16 / 3 = 5.333 (4 more than before)
        Deviations: -0.333, 0.667, -0.333 (exactly the same)
        So variance = 0.222 and SD = 0.471 (no change)

Algorithm:
    1. Write a function for the population SD (divide by N).
    2. Find the mean and SD of the original data.
    3. Add 4 to every value and find the mean and SD again.
    4. Compare the results.
"""
import math


def pop_sd(values):
    mu = sum(values) / len(values)
    return math.sqrt(sum((x - mu) ** 2 for x in values) / len(values))


original = [1, 2, 1]
shifted = [x + 4 for x in original]

for name, d in [("Original", original), ("Each + 4", shifted)]:
    print(f"{name:9}: {d}  mean = {sum(d)/len(d):.4f}  population SD = {pop_sd(d):.4f}")

print("Change in SD =", round(pop_sd(shifted) - pop_sd(original), 4))
print("Answer: the population SD does not change. Only the mean moves up by 4.")

# ---------------- Real output (run on 2026-12-05) ----------------
# Original : [1, 2, 1]  mean = 1.3333  population SD = 0.4714
# Each + 4 : [5, 6, 5]  mean = 5.3333  population SD = 0.4714
# Change in SD = 0.0
# Answer: the population SD does not change. Only the mean moves up by 4.
