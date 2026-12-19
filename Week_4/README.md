# Week_4 – Data Visualisation

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_4/Week_4_Colab.ipynb)

## Notes
Three questions on the World Happiness dataset: bar chart vs average, GDP vs happiness scatter, correlation heatmap.

**Data:** `world_happiness_dataset.csv` (20 countries, 8 columns).

## How to run
```bash
cd Week_4
pip install -r ../requirements.txt
python run_all.py
```
Or click the **Open in Colab** badge and choose *Runtime → Run all*.

## Questions

### 1. `q1_highest_lowest_vs_average.py`
**Question:** Which countries score highest and lowest on happiness,
and how do they compare to the group average?

**What to find:**
```
- The group average (mean) Happiness_Score of the 20 countries.
- The top 3 and bottom 3 countries.
- How far each country is above or below the average.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
 Brazil             6.98           1.81
Finland             6.67           1.50

Bottom 3 (least happy):
     Country  Happiness_Score  Diff_from_Avg
     Denmark             3.61          -1.56
     Germany             3.61          -1.56
South Africa             3.53          -1.64

Countries above average: 10 of 20

Chart saved: charts/q1_happiness_vs_average.png
```

### 2. `q2_gdp_vs_happiness_life_expectancy.py`
**Question:** Does higher GDP per capita correspond to higher happiness,
and where does life expectancy fit in?

**What to find:**
```
- Pearson correlation (r) between GDP_per_Capita and Happiness_Score.
- Correlation between Healthy_Life_Expectancy and Happiness_Score,
and between GDP and life expectancy.
- A scatter plot that shows all three variables at once.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
r(GDP_per_Capita, Happiness_Score) = +0.014  -> none
r(Healthy_Life_Expectancy, Happiness_Score) = +0.160  -> weak
r(GDP_per_Capita, Healthy_Life_Expectancy) = +0.201  -> weak

Trend line: Happiness = 5.11 + 0.06 x GDP

Chart saved: charts/q2_gdp_happiness_life_expectancy.png
```

### 3. `q3_correlation_heatmap.py`
**Question:** If GDP isn't driving happiness here, which variables actually
correlate with one another?

**What to find:**
```
- The full Pearson correlation matrix of all 7 numeric variables.
- The strongest pairs (largest |r|), positive or negative.
- Which variable is most related to Happiness_Score.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
        Happiness_Score Perceptions_of_Corruption -0.34
Healthy_Life_Expectancy Perceptions_of_Corruption -0.30

Correlation with Happiness_Score (sorted):
Perceptions_of_Corruption   -0.34
Healthy_Life_Expectancy      0.16
Generosity                  -0.15
Freedom_to_Make_Choices      0.08
Social_Support               0.02
GDP_per_Capita               0.01

Chart saved: charts/q3_correlation_heatmap.png
```

## Charts
![q1_happiness_vs_average](charts/q1_happiness_vs_average.png)
![q2_gdp_happiness_life_expectancy](charts/q2_gdp_happiness_life_expectancy.png)
![q3_correlation_heatmap](charts/q3_correlation_heatmap.png)
