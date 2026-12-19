"""
MSE 803 Data Analytics - Week 3 - Summary Statistics Exercise
Q4 (part 1). Height data - mean, variance and SD with BASIC Python

Question:
    Height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]
    Calculate the mean, variance and standard deviation.
    1. Use basic Python code (no libraries).

What to find:
    Mean, variance and SD. The slide does not say population or sample,
    so we show both:
        Population (divide by N)     - treat the 10 people as the whole group
        Sample     (divide by N - 1) - treat them as a sample of a bigger group

Hand-worked calculation:
    Sum = 1761, N = 10, Mean = 176.1
    Deviations: -2.1, 9.9, -11.1, -3.1, 3.9, 5.9, -1.1, 1.9, -13.1, 8.9
    Squares:    4.41, 98.01, 123.21, 9.61, 15.21, 34.81, 1.21, 3.61, 171.61, 79.21
    Sum of squares = 540.9
    Population variance = 540.9 / 10 = 54.09,  SD = 7.35
    Sample variance     = 540.9 / 9  = 60.10,  SD = 7.75

Algorithm:
    1. Store heights in a list.
    2. Use a for loop to add the values and count them (no sum/len shortcuts
       needed, but they are basic Python too).
    3. Mean = total / count.
    4. Loop again: add (x - mean) ** 2 to get the sum of squares.
    5. Variance = sum of squares / N (or N - 1).
    6. SD = variance ** 0.5 (square root without importing math).
"""
height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]

# Step 1: mean
total = 0
count = 0
for h in height:
    total += h
    count += 1
mean = total / count

# Step 2: sum of squared deviations
sum_sq = 0
for h in height:
    sum_sq += (h - mean) ** 2

# Step 3: variance and SD
pop_var = sum_sq / count
pop_sd = pop_var ** 0.5
sample_var = sum_sq / (count - 1)
sample_sd = sample_var ** 0.5

print("Heights:", height)
print("Total =", total, "| Count =", count)
print("Mean =", round(mean, 4))
print("Sum of squared deviations =", round(sum_sq, 4))
print("Population variance =", round(pop_var, 4))
print("Population SD       =", round(pop_sd, 4))
print("Sample variance     =", round(sample_var, 4))
print("Sample SD           =", round(sample_sd, 4))

# ---------------- Real output (run on 2026-12-05) ----------------
# Heights: [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]
# Total = 1761 | Count = 10
# Mean = 176.1
# Sum of squared deviations = 540.9
# Population variance = 54.09
# Population SD       = 7.3546
# Sample variance     = 60.1
# Sample SD           = 7.7524
