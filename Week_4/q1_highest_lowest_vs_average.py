"""
Week 4 - Data Visualisation | World Happiness dataset
=====================================================
Question 1:
    Which countries score highest and lowest on happiness,
    and how do they compare to the group average?

What to find:
    - The group average (mean) Happiness_Score of the 20 countries.
    - The top 3 and bottom 3 countries.
    - How far each country is above or below the average.

Step-by-step algorithm:
    1. Load the CSV file with pandas.
    2. Compute the mean Happiness_Score.
    3. Sort the countries from highest to lowest score.
    4. Take the first 3 rows (highest) and last 3 rows (lowest).
    5. Compute "difference from average" = score - mean.
    6. Draw a horizontal bar chart (sorted), colour bars above the
       average in one colour and below in another, and add a dashed
       vertical line for the average.
    7. Save the chart as PNG and print the results.

Chart choice: a sorted bar chart compares categories (countries) best;
the reference line shows the average at a glance.
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "world_happiness_dataset.csv")

# Step 2: group average
mean_score = df["Happiness_Score"].mean()

# Step 3-5: sort, top/bottom, difference from average
ranked = df.sort_values("Happiness_Score", ascending=False).reset_index(drop=True)
ranked["Diff_from_Avg"] = (ranked["Happiness_Score"] - mean_score).round(2)
top3 = ranked.head(3)[["Country", "Happiness_Score", "Diff_from_Avg"]]
bottom3 = ranked.tail(3)[["Country", "Happiness_Score", "Diff_from_Avg"]]

print(f"Group average happiness score: {mean_score:.2f}")
print("\nTop 3 (happiest):")
print(top3.to_string(index=False))
print("\nBottom 3 (least happy):")
print(bottom3.to_string(index=False))
print(f"\nCountries above average: {(ranked['Diff_from_Avg'] > 0).sum()} of {len(ranked)}")

# Step 6: chart
plot_df = ranked.sort_values("Happiness_Score")
colours = ["#2a9d8f" if s >= mean_score else "#e76f51" for s in plot_df["Happiness_Score"]]
fig, ax = plt.subplots(figsize=(9, 7))
ax.barh(plot_df["Country"], plot_df["Happiness_Score"], color=colours)
ax.axvline(mean_score, color="black", linestyle="--", linewidth=1.2)
ax.text(mean_score + 0.05, 0.2, f"Average = {mean_score:.2f}", fontsize=9)
ax.set_title("Happiness score by country vs group average")
ax.set_xlabel("Happiness score")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
(HERE / "charts").mkdir(exist_ok=True)
plt.savefig(HERE / "charts" / "q1_happiness_vs_average.png", dpi=150)
print("\nChart saved: charts/q1_happiness_vs_average.png")

# ---------------- REAL OUTPUT ----------------
# Group average happiness score: 5.17
# 
# Top 3 (happiest):
# Country  Happiness_Score  Diff_from_Avg
#  Canada             7.34           2.17
#  Brazil             6.98           1.81
# Finland             6.67           1.50
# 
# Bottom 3 (least happy):
#      Country  Happiness_Score  Diff_from_Avg
#      Denmark             3.61          -1.56
#      Germany             3.61          -1.56
# South Africa             3.53          -1.64
# 
# Countries above average: 10 of 20
# 
# Chart saved: charts/q1_happiness_vs_average.png
