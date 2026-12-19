"""
Week 4 - Data Visualisation | World Happiness dataset
=====================================================
Question 3:
    If GDP isn't driving happiness here, which variables actually
    correlate with one another?

What to find:
    - The full Pearson correlation matrix of all 7 numeric variables.
    - The strongest pairs (largest |r|), positive or negative.
    - Which variable is most related to Happiness_Score.

Step-by-step algorithm:
    1. Load the CSV and keep only the numeric columns.
    2. Compute the correlation matrix with df.corr().
    3. Turn the upper triangle into a list of pairs, sort by |r|.
    4. Print the top 5 pairs and the correlations with Happiness_Score.
    5. Draw a Seaborn heatmap (lower triangle only, diverging
       colour map centred on 0, values written in each cell).
    6. Save the chart.

Note: correlation is not causation, and with only 20 rows a single
country can change r a lot.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "world_happiness_dataset.csv")
num = df.select_dtypes("number")

corr = num.corr().round(2)
print("Correlation matrix:")
print(corr.to_string())

# Pairs from the upper triangle
mask_upper = np.triu(np.ones(corr.shape, dtype=bool), k=1)
pairs = corr.where(mask_upper).stack().reset_index()
pairs.columns = ["Variable_1", "Variable_2", "r"]
pairs["abs_r"] = pairs["r"].abs()
pairs = pairs.sort_values("abs_r", ascending=False)
print("\nTop 5 strongest pairs:")
print(pairs.head(5)[["Variable_1", "Variable_2", "r"]].to_string(index=False))

print("\nCorrelation with Happiness_Score (sorted):")
print(corr["Happiness_Score"].drop("Happiness_Score")
      .sort_values(key=abs, ascending=False).to_string())

# Heatmap
mask = np.triu(np.ones(corr.shape, dtype=bool))
fig, ax = plt.subplots(figsize=(9, 7))
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="RdBu_r",
            vmin=-1, vmax=1, center=0, linewidths=0.5, ax=ax,
            cbar_kws={"label": "Pearson r"})
ax.set_title("Correlation heatmap - World Happiness variables")
plt.tight_layout()
(HERE / "charts").mkdir(exist_ok=True)
plt.savefig(HERE / "charts" / "q3_correlation_heatmap.png", dpi=150)
print("\nChart saved: charts/q3_correlation_heatmap.png")

# ---------------- REAL OUTPUT ----------------
# Correlation matrix:
#                            Happiness_Score  GDP_per_Capita  Social_Support  Healthy_Life_Expectancy  Freedom_to_Make_Choices  Generosity  Perceptions_of_Corruption
# Happiness_Score                       1.00            0.01            0.02                     0.16                     0.08       -0.15                      -0.34
# GDP_per_Capita                        0.01            1.00            0.24                     0.20                    -0.18       -0.15                       0.05
# Social_Support                        0.02            0.24            1.00                    -0.16                    -0.36        0.01                       0.41
# Healthy_Life_Expectancy               0.16            0.20           -0.16                     1.00                     0.13       -0.22                      -0.30
# Freedom_to_Make_Choices               0.08           -0.18           -0.36                     0.13                     1.00       -0.56                      -0.16
# Generosity                           -0.15           -0.15            0.01                    -0.22                    -0.56        1.00                       0.16
# Perceptions_of_Corruption            -0.34            0.05            0.41                    -0.30                    -0.16        0.16                       1.00
# 
# Top 5 strongest pairs:
#              Variable_1                Variable_2     r
# Freedom_to_Make_Choices                Generosity -0.56
#          Social_Support Perceptions_of_Corruption  0.41
#          Social_Support   Freedom_to_Make_Choices -0.36
#         Happiness_Score Perceptions_of_Corruption -0.34
# Healthy_Life_Expectancy Perceptions_of_Corruption -0.30
# 
# Correlation with Happiness_Score (sorted):
# Perceptions_of_Corruption   -0.34
# Healthy_Life_Expectancy      0.16
# Generosity                  -0.15
# Freedom_to_Make_Choices      0.08
# Social_Support               0.02
# GDP_per_Capita               0.01
# 
# Chart saved: charts/q3_correlation_heatmap.png
