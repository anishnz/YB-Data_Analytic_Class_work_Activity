"""
Week 4 - Data Visualisation | World Happiness dataset
=====================================================
Question 2:
    Does higher GDP per capita correspond to higher happiness,
    and where does life expectancy fit in?

What to find:
    - Pearson correlation (r) between GDP_per_Capita and Happiness_Score.
    - Correlation between Healthy_Life_Expectancy and Happiness_Score,
      and between GDP and life expectancy.
    - A scatter plot that shows all three variables at once.

Step-by-step algorithm:
    1. Load the CSV file.
    2. Compute r for GDP vs Happiness, Life Expectancy vs Happiness,
       and GDP vs Life Expectancy using df.corr().
    3. Draw a scatter plot: x = GDP, y = Happiness,
       colour AND size of points = Healthy_Life_Expectancy
       (a third variable shown with a visual channel).
    4. Add a straight trend line (numpy polyfit, degree 1).
    5. Label each point with the country name.
    6. Save the chart and print the results with an interpretation.

Rule of thumb for |r|: < 0.1 none, 0.1-0.3 weak, 0.3-0.5 moderate, > 0.5 strong.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "world_happiness_dataset.csv")

def strength(r):
    a = abs(r)
    return "none" if a < 0.1 else "weak" if a < 0.3 else "moderate" if a < 0.5 else "strong"

pairs = [("GDP_per_Capita", "Happiness_Score"),
         ("Healthy_Life_Expectancy", "Happiness_Score"),
         ("GDP_per_Capita", "Healthy_Life_Expectancy")]
for a, b in pairs:
    r = df[a].corr(df[b])
    print(f"r({a}, {b}) = {r:+.3f}  -> {strength(r)}")

# Trend line
slope, intercept = np.polyfit(df["GDP_per_Capita"], df["Happiness_Score"], 1)
print(f"\nTrend line: Happiness = {intercept:.2f} + {slope:.2f} x GDP")

# Scatter chart
fig, ax = plt.subplots(figsize=(10, 7))
sc = ax.scatter(df["GDP_per_Capita"], df["Happiness_Score"],
                c=df["Healthy_Life_Expectancy"], cmap="viridis",
                s=(df["Healthy_Life_Expectancy"] - 35) * 8,
                edgecolor="black", alpha=0.85)
xs = np.linspace(df["GDP_per_Capita"].min(), df["GDP_per_Capita"].max(), 50)
ax.plot(xs, intercept + slope * xs, "--", color="grey", label="Trend line")
for _, row in df.iterrows():
    ax.annotate(row["Country"], (row["GDP_per_Capita"], row["Happiness_Score"]),
                fontsize=8, xytext=(5, 4), textcoords="offset points")
cbar = plt.colorbar(sc, ax=ax)
cbar.set_label("Healthy life expectancy (years)")
ax.set_title("GDP per capita vs happiness (colour and size = life expectancy)")
ax.set_xlabel("GDP per capita (index)")
ax.set_ylabel("Happiness score")
ax.legend(loc="lower right")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
(HERE / "charts").mkdir(exist_ok=True)
plt.savefig(HERE / "charts" / "q2_gdp_happiness_life_expectancy.png", dpi=150)
print("\nChart saved: charts/q2_gdp_happiness_life_expectancy.png")

# ---------------- REAL OUTPUT ----------------
# r(GDP_per_Capita, Happiness_Score) = +0.014  -> none
# r(Healthy_Life_Expectancy, Happiness_Score) = +0.160  -> weak
# r(GDP_per_Capita, Healthy_Life_Expectancy) = +0.201  -> weak
# 
# Trend line: Happiness = 5.11 + 0.06 x GDP
# 
# Chart saved: charts/q2_gdp_happiness_life_expectancy.png
