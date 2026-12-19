# Week_2 – Statistics, Linear Algebra and Machine Learning

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_2/Week_2_Colab.ipynb)

## Notes
26 short questions on statistics, linear algebra and machine learning, with charts.

**Data:** `shop_data.py` (shared small data), `Housing.csv` (class exercise data).

## How to run
```bash
cd Week_2
pip install -r ../requirements.txt
python run_all.py
```
Or click the **Open in Colab** badge and choose *Runtime → Run all*.

## Questions

### 1. `q01_trend_check_busy_tuesday.py`
**Question:** Tuesday had 90 orders. The four Tuesdays before had 52, 88, 56 and 89. Should we tell
the team that orders are rising?

**What to find:**
```
Whether 90 orders on one Tuesday shows a real upward trend.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Mean of earlier 4 Tuesdays: 71.25
Range of earlier 4 Tuesdays: 52 to 89
This week minus earlier max: 1
[chart saved: charts/q01_trend_check_busy_tuesday.png]
```

### 2. `q02_research_question_items_vs_days.py`
**Question:** Do more items mean slower deliveries?
- Theory: bigger orders take longer to pack.
- Prediction: within the same delivery method, orders with more items take longer.

**What to find:**
```
Whether orders with more items take longer, inside each delivery method.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
  O02      2              1
  O08      3              1
  O04      4              2
  correlation(items, days) = 0.0 

Standard
order  items  delivery_days
  O01      1              4
  O05      2              5
  O03      3              3
  O07      4              4
  correlation(items, days) = -0.32
```

### 3. `q03_variable_types.py`
**Question:** Name the type of each column.

**What to find:**
```
The type of each column (nominal, ordinal, binary, discrete, continuous, identifier).
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
column                              type pandas dtype
        order                        Identifier          str
       method             Categorical – nominal     category
        items              Numerical – discrete        int64
        value    Numerical – continuous (money)      float64
delivery_days Numerical – discrete (whole days)        int64
       rating             Categorical – ordinal     category
         late              Categorical – binary         bool

Median rating (ordinal data can have a median): Good
```

### 4. `q04_data_cleaning_missing_value.py`
**Question:** Order values are $18, $21, blank, $24. What is the average, and how do we report the
blank?

**What to find:**
```
The average of $18, $21, blank, $24, and how many values are missing.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Missing values: 1 of 4
Mean of the observed values: $ 21.0
```

### 5. `q05_ratios_proportions_rates.py`
**Question:** Over four days there were 6 late and 14 on-time orders. Find the ratio, the percentage
late and the rate per day.

**What to find:**
```
The ratio, percentage late and late deliveries per day (6 late, 14 on time, 4 days).
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Ratio late : on time = 6:14  (simplified 3:7)
Proportion late = 6/20 = 0.30 = 30%
Rate = 6 late / 4 days = 1.5 late deliveries per day
```

### 6. `q06_mean_median_mode_range.py`
**Question:** Order values are $10, $12, $12, $16, $50. Find the mean, median, mode and range.

**What to find:**
```
The mean, median, mode and range of $10, $12, $12, $16, $50.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Mean   = 20.0
Median = 12.0
Mode   = [12]
Range  = 40
```

### 7. `q07_variance_standard_deviation.py`
**Question:** For $10, $20 and $30, find the population variance and standard deviation.

**What to find:**
```
The population variance and standard deviation of $10, $20, $30.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Mean = 20.0
Squared deviations = [100.   0. 100.]
Population variance (ddof=0) = 66.7 dollars²
Population SD       (ddof=0) = 8.2 dollars
For comparison, sample variance (ddof=1) = 100.0 and sample SD = 10.0
```

### 8. `q08_weighted_average.py`
**Question:** Shop A averages $20 over 90 orders. Shop B averages $50 over 10 orders. What is the
overall mean?

**What to find:**
```
The overall mean of two shops with different order counts.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Mean across all 100 orders (weighted by orders) = $ 23.0
Equal weight per shop                         = $ 35.0
Example 70/30 weighting                       = $ 29.0
```

### 9. `q09_data_visualisation_uni_bi_multi.py`
**Question:** Show a univariate, a bivariate and a multivariate view of the shop orders.

**What to find:**
```
Univariate, bivariate and multivariate views of the shop orders.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
[chart saved: charts/q09_data_visualisation_uni_bi_multi.png]
```

### 10. `q10_confidence_interval_hypothesis_test.py`
**Question:** A sample of 60 orders averaged $24. The slide gives a margin of error of $3. Find the
95% confidence interval, and test the manager's claim that the true average is $30.

**What to find:**
```
The 95% confidence interval and whether the claim of $30 is rejected.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Descriptive: these 60 orders averaged $ 24
95% CI = $21 to $27
Standard error ≈ $1.53
z = -3.92, two-sided p-value = 0.00009
Is $30 inside the CI? False
```

### 11. `q11_association_correlation.py`
**Question:** (a) Is delivery method associated with lateness? (b) Do item count and order value rise
together?

**What to find:**
```
(a) Whether method is linked to lateness. (b) The correlation of items and value.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
(a) Method vs late
late      No  Yes  All
method                
Express    4    0    4
Standard   1    3    4
All        5    3    8 

(b) Correlation items vs value (orders with both values): 0.989 | n = 7
```

### 12. `q12_median_age_group.py`
**Question:** U.S. population in 2010: under 18 = 24.0%, 18–44 = 36.6%, 45–64 = 26.4%, 65+ = 13.0%.
Which group contains the median age?

**What to find:**
```
The age group that contains the median age (U.S. 2010).
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
group  percent  cumulative
   Under 18     24.0        24.0
   18 to 44     36.6        60.6
   45 to 64     26.4        87.0
65 and over     13.0       100.0

Median age group: 18 to 44
```

### 13. `q13_scalars_vectors_matrices_tensors.py`
**Question:** Show each data shape with numbers.

**What to find:**
```
The number of dimensions and shape of a scalar, vector, matrix and tensor.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Scalar  ndim=0  shape=()
Vector  ndim=1  shape=(3,)
Matrix  ndim=2  shape=(2, 3)
Tensor  ndim=3  shape=(2, 2, 3)
```

### 14. `q14_dot_product_prediction.py`
**Question:** Prediction = 5 + 8 × item count + 2 × gift wrap. Predict an order with 3 items and gift
wrap (= 1).

**What to find:**
```
The predicted value of an order with 3 items and gift wrap.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Dot product = 26
Prediction  = $ 31
```

### 15. `q15_l1_l2_norms.py`
**Question:** Find the L1 and L2 norms of the vector from (0, 0) to (3, 4).

**What to find:**
```
The L1 and L2 norms of the vector (3, 4).
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
L1 norm = 7.0
L2 norm = 5.0
```

### 16. `q16_loss_function_mse.py`
**Question:** Two orders actually cost $20 and $30. Model 1 predicts $17 and $34. Model 2 predicts $19
and $32. Find the residuals and the MSE (mean squared error) for each. Which is better?

**What to find:**
```
The residuals and MSE of two candidate models, and which is better.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
model predicted residuals  MSE
 First set of weights  [17, 34]   [3, -4] 12.5
Second set of weights  [19, 32]   [1, -2]  2.5
```

### 17. `q17_lasso_ridge_regularisation.py`
**Question:** Predict delivery time with several inputs. Show that Lasso (L1) can set a weight to
exactly 0, while Ridge (L2) only shrinks weights.

**What to find:**
```
How Lasso (L1) and Ridge (L2) change the regression weights.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Linear (no penalty)  Ridge (L2, alpha=1)  Lasso (L1, alpha=0.3)
items                     -0.492               -0.058                 -0.000
value                      0.458                0.036                 -0.000
is_standard                1.061                0.939                  0.772
```

### 18. `q18_svm_classification.py`
**Question:** Classify orders as on time or late using a boundary with a wide margin.

**What to find:**
```
A boundary that separates late and on-time orders, and a prediction for a new order.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Training accuracy: 0.875
Support vectors (the closest points):
 [[1. 3.]
 [0. 4.]
 [0. 1.]
 [1. 1.]
 [1. 2.]
 [1. 4.]]
New Standard order with 2 items → late? True
```

### 19. `q19_supervised_learning_setup.py`
**Question:** Write the task, experience and performance measure. Then set up the same inputs for a
classification target and a regression target.

**What to find:**
```
The task, experience and performance, and the inputs and targets for classification and
regression.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Inputs X:
    items  value  is_standard
0      1   12.0            1
1      2   23.0            0
2      3   31.0            1
3      4   38.0            0
5      1   15.0            0
6      4   42.0            1
7      3   29.0            0

Classification target: ['Yes', 'No', 'No', 'No', 'No', 'Yes', 'No']
Regression target    : [4, 1, 3, 2, 2, 4, 1]
```

### 20. `q20_kmeans_clustering.py`
**Question:** Group orders with similar item counts and values, without using any labels.

**What to find:**
```
Groups of similar orders based on items and value, with no labels.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
  O03      3   31.0        0
  O08      3   29.0        0
  O07      4   42.0        0
  O01      1   12.0        1
  O02      2   23.0        1
  O06      1   15.0        1

Cluster means:
          items  value
cluster              
0          3.5   35.0
1          1.3   16.7
```

### 21. `q21_reinforcement_federated_learning.py`
**Question:** Explain both ideas with a small example.

**What to find:**
```
A tiny example of federated averaging and of a reward-based policy.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Federated average of weights (weighted by orders): [0.82 1.14]
Average rewards: {'pack now': np.float64(-1.3333333333333333), 'wait and batch': np.float64(-3.0)}
Learned policy: choose → pack now
```

### 22. `q22_model_evaluation_baseline.py`
**Question:** Baseline MAE is 7 days. Model MAE is 5 days. Does the model beat the baseline? Also show
how a time-ordered split and a median baseline work.

**What to find:**
```
Whether the model beats the baseline, and a demo of a time-ordered median baseline.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Improvement = 2 days = 28.6% lower MAE
[chart saved: charts/q22_model_evaluation_baseline.png]
Training median delivery days: 2.5
Test actual: [4, 1] | baseline prediction: [2.5, 2.5]
Baseline MAE on test orders: 1.5
```

### 23. `q23_data_cleaning_inspect.py`
**Question:** Create a DataFrame from the order table. Show the first five rows. Check the column
types, count missing values and explain how you will handle them. Use the seven known
values for a first summary and report the missing value.

**What to find:**
```
The first five rows, column types, missing values, and a summary of the 7 known order
values.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Step 5 – summary of order value (known values only)
count     7.00
mean     27.14
std      11.19
min      12.00
25%      19.00
50%      29.00
75%      34.50
max      42.00
Name: value, dtype: float64

Report: 7 known values, 1 missing (order O05).
```

### 24. `q24_data_visualisation_compare_methods.py`
**Question:** Compare standard and express orders. Report the count, mean, median and sample standard
deviation of delivery time for each method. Draw a bar chart of mean delivery time.

**What to find:**
```
Count, mean, median and sample SD of delivery days for each method, plus a bar chart.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Check: mean = 2.0 | median = 2.0 | sample SD = 1.0

Delivery days by method
          count  mean  median  sample_sd
method                                  
Express       4   1.5     1.5       0.58
Standard      4   4.0     4.0       0.82
[chart saved: charts/q24_data_visualisation_compare_methods.png]
```

### 25. `q25_correlation_analysis.py`
**Question:** Plot item count against order value and compute the correlation. Report the coefficient
and how many orders had both values.

**What to find:**
```
The correlation of item count and order value, and how many orders had both values.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Orders with both values: 7
Pearson correlation r = 0.989
p-value = 0.00003
[chart saved: charts/q25_correlation_analysis.png]
```

### 26. `q26_exit_check.py`
**Question:** A teammate says, "Standard orders took longer, so the delivery method caused every delay." You have delivery times, item counts and delivery methods. What would you do next?
1. Choose a summary to compare methods.
2. Write one order as a feature vector.
3. Name one other explanation for a delay.
4. Give an example of a prediction you could test.

**What to find:**
```
A summary to compare methods, a feature vector, another cause of delay and a testable
prediction.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Express           1.5        1.5       0.0
Standard          4.0        4.0      75.0

2) O07 as a feature vector [is_standard, items, value] = [ 1.  4. 42.]

3) Mean items by method:
method
Express     2.5
Standard    2.5
Name: items, dtype: float64

4) Standard orders, items vs days r = -0.32
```

## Charts
![q01_trend_check_busy_tuesday](charts/q01_trend_check_busy_tuesday.png)
![q09_data_visualisation_uni_bi_multi](charts/q09_data_visualisation_uni_bi_multi.png)
![q22_model_evaluation_baseline](charts/q22_model_evaluation_baseline.png)
![q24_data_visualisation_compare_methods](charts/q24_data_visualisation_compare_methods.png)
![q25_correlation_analysis](charts/q25_correlation_analysis.png)
