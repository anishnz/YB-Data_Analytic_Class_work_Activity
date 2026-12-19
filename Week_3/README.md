# Week_3 – Summary Statistics

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_3/Week_3_Colab.ipynb)

## Notes
Mean, variance and standard deviation (population vs sample), by hand, with basic Python and with NumPy.

**Data:** `messy_dataset.csv` (Week 3 cleaning practice data).

## How to run
```bash
cd Week_3
pip install -r ../requirements.txt
python run_all.py
```
Or click the **Open in Colab** badge and choose *Runtime → Run all*.

## Questions

### 1. `q1_mean_population_sd.py`
**Question:** Find the mean and population standard deviation for the data set
6, 3, 3, 2, 2

**What to find:**
```
1. Mean (mu)
2. Population standard deviation (sigma) - divide by N
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Data: [6, 3, 3, 2, 2]
N = 5
Mean = 3.2
Squared deviations: [7.84, 0.04, 0.04, 1.44, 1.44]
Sum of squares = 10.8
Population variance = 2.16
Population SD = 1.4697
Check with statistics.pstdev = 1.4697
```

### 2. `q2_mean_sample_sd.py`
**Question:** Find the mean and sample standard deviation for the data set
2, 4, 7, 9, 10

**What to find:**
```
1. Mean (x-bar)
2. Sample standard deviation (s) - divide by n - 1
Why n - 1?
A sample usually spreads a little less than the full population.
Dividing by n - 1 (Bessel's correction) makes the estimate fairer.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Data: [2, 4, 7, 9, 10]
n = 5
Mean = 6.4
Squared deviations: [19.36, 5.76, 0.36, 6.76, 12.96]
Sum of squares = 45.2
Sample variance = 11.3
Sample SD = 3.3615
Check with statistics.stdev = 3.3615
```

### 3. `q3_shift_effect_on_sd.py`
**Question:** Consider the small population: 1, 2, 1.
If each number is increased by 4, how will the population
standard deviation change?

**What to find:**
```
1. Population SD of 1, 2, 1
2. Population SD of 5, 6, 5 (each value + 4)
3. Compare the two
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Original : [1, 2, 1]  mean = 1.3333  population SD = 0.4714
Each + 4 : [5, 6, 5]  mean = 5.3333  population SD = 0.4714
Change in SD = 0.0
Answer: the population SD does not change. Only the mean moves up by 4.
```

### 4. `q4a_height_basic_python.py`
**Question:** Height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]
Calculate the mean, variance and standard deviation.
1. Use basic Python code (no libraries).

**What to find:**
```
Mean, variance and SD. The slide does not say population or sample,
so we show both:
Population (divide by N)     - treat the 10 people as the whole group
Sample     (divide by N - 1) - treat them as a sample of a bigger group
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Heights: [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]
Total = 1761 | Count = 10
Mean = 176.1
Sum of squared deviations = 540.9
Population variance = 54.09
Population SD       = 7.3546
Sample variance     = 60.1
Sample SD           = 7.7524
```

### 5. `q4b_height_numpy.py`
**Question:** Height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]
Calculate the mean, variance and standard deviation.
2. Use NumPy.

**What to find:**
```
Mean, variance and SD using NumPy functions.
Important NumPy note (ddof = "delta degrees of freedom"):
np.var(x) and np.std(x) divide by N by default (ddof=0) -> POPULATION
np.var(x, ddof=1) and np.std(x, ddof=1) divide by N - 1  -> SAMPLE
(pandas .var() and .std() use ddof=1 by default, so be careful.)
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Heights: [174 186 165 173 180 182 175 178 163 185]
Mean                (np.mean)          = 176.1
Population variance (np.var)           = 54.09
Population SD       (np.std)           = 7.3546
Sample variance     (np.var, ddof=1)   = 60.1
Sample SD           (np.std, ddof=1)   = 7.7524
```
