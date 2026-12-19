"""
Week 5 - Q5: Practice dashboard for the Retail Sales dataset
============================================================
Question:
    Using Retail_Sales_sample-Dataset.xlsx, build a dashboard that answers:
      a) Which product category and region bring the most sales and profit?
      b) How do sales change month by month?
      c) Does a bigger discount mean lower profit?
    Include KPI cards and a REGION slicer.

What to find:
    KPI cards (Total Sales, Total Profit, Profit Margin), sales by category,
    profit by region, monthly sales trend, discount-vs-profit scatter with
    the correlation coefficient r.

Step-by-step algorithm:
    Step 1: Load the data; quick quality check (nulls, duplicates, types).
    Step 2: Apply the slicer (REGION).
    Step 3: KPI measures: SUM sales, SUM profit, DIVIDE(profit, sales).
    Step 4: Group by Product Category (bar) and Region (bar).
    Step 5: Group by month (line).
    Step 6: Scatter Discount (%) vs Profit and compute Pearson r.
    Step 7: Lay out visuals with one theme; save PNG.

Lecturer note (data quality!):
    This sample has odd pairs such as Category "Electronics" with Product
    "Sofa". In a real report you would raise this with the data owner
    before trusting category totals. We report it, we do not hide it.
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REGION = "All"         # <-- SLICER: "All", "North", "South", "East", "West"

HERE = Path(__file__).parent
(HERE / "charts").mkdir(exist_ok=True)
df = pd.read_excel(HERE / "Retail_Sales_sample-Dataset.xlsx")          # Step 1
print(f"Rows={len(df)}, nulls={int(df.isna().sum().sum())}, duplicates={int(df.duplicated().sum())}")
expected = {"Electronics": {"Laptop", "Phone", "Tablet"},
            "Clothing": {"T-shirt", "Shoes", "Jeans"},
            "Furniture": {"Sofa", "Chair", "Desk"}}
mismatch = df[[p not in expected[c] for c, p in zip(df["Product Category"], df["Product Name"])]]
print(f"Category/Product mismatches: {len(mismatch)} of {len(df)} rows")

if REGION != "All":                                                     # Step 2
    df = df[df["Region"] == REGION]

sales, profit = df["Sales Amount"].sum(), df["Profit"].sum()            # Step 3
margin = profit / sales if sales else 0
by_cat = df.groupby("Product Category")["Sales Amount"].sum().sort_values()   # Step 4
by_reg = df.groupby("Region")["Profit"].sum().sort_values()
by_month = df.groupby(df["Order Date"].dt.to_period("M").astype(str))["Sales Amount"].sum()  # Step 5
r = df["Discount (%)"].corr(df["Profit"])                               # Step 6

MAIN = "#2f5d8a"
fig = plt.figure(figsize=(14, 8))                                       # Step 7
fig.suptitle(f"Retail Sales Dashboard  |  Region slicer: {REGION}", fontsize=16, fontweight="bold")
gs = fig.add_gridspec(2, 4, height_ratios=[1, 2])
for i, (lab, val) in enumerate([("Total Sales", f"${sales:,.0f}"),
                                ("Total Profit", f"${profit:,.0f}"),
                                ("Profit Margin", f"{margin:.1%}")]):
    ax = fig.add_subplot(gs[0, i]); ax.axis("off")
    ax.text(0.5, 0.55, val, ha="center", fontsize=26, fontweight="bold", color=MAIN)
    ax.text(0.5, 0.2, lab, ha="center", fontsize=12, color="grey")
ax = fig.add_subplot(gs[1, 0]); ax.barh(by_cat.index, by_cat.values, color=MAIN)
ax.set_title("Sales by category"); ax.set_xlabel("Sales ($)")
ax = fig.add_subplot(gs[1, 1]); ax.barh(by_reg.index, by_reg.values, color=MAIN)
ax.set_title("Profit by region"); ax.set_xlabel("Profit ($)")
ax = fig.add_subplot(gs[1, 2]); ax.plot(by_month.index, by_month.values, marker="o", color=MAIN)
ax.set_title("Sales by month"); ax.set_ylabel("Sales ($)")
ax = fig.add_subplot(gs[1, 3]); ax.scatter(df["Discount (%)"], df["Profit"], color=MAIN, alpha=0.6)
ax.set_title(f"Discount vs profit (r = {r:.2f})"); ax.set_xlabel("Discount (%)"); ax.set_ylabel("Profit ($)")
fig.tight_layout()
out = HERE / "charts" / f"q5_retail_dashboard_{REGION}.png"
fig.savefig(out, dpi=120)

print(f"\nSlicer = {REGION}")
print(f"KPI  Total Sales = ${sales:,.2f} | Total Profit = ${profit:,.2f} | Margin = {margin:.2%}")
print("\nSales by category:"); print(by_cat.sort_values(ascending=False).round(2).to_string())
print("\nProfit by region:"); print(by_reg.sort_values(ascending=False).round(2).to_string())
print("\nSales by month:"); print(by_month.round(2).to_string())
print(f"\nCorrelation Discount vs Profit: r = {r:.3f}")
print(f"Saved dashboard: charts/{out.name}")

# ---------------- REAL OUTPUT (python q5_retail_sales_dashboard.py) ----------
# Rows=100, nulls=0, duplicates=0
# Category/Product mismatches: 63 of 100 rows
# 
# Slicer = All
# KPI  Total Sales = $50,967.84 | Total Profit = $8,557.71 | Margin = 16.79%
# 
# Sales by category:
# Product Category
# Clothing       21557.56
# Electronics    19395.59
# Furniture      10014.69
# 
# Profit by region:
# Region
# West     2894.98
# North    2643.63
# East     1668.34
# South    1350.76
# 
# Sales by month:
# Order Date
# 2025-01    16575.26
# 2025-02    12834.98
# 2025-03    21557.60
# 
# Correlation Discount vs Profit: r = 0.025
# Saved dashboard: charts/q5_retail_dashboard_All.png
