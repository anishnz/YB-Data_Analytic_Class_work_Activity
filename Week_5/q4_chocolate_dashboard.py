"""
Week 5 - Activity 2 (Dashboard Design Challenge) - Q4: Chocolate dashboard
==========================================================================
Question:
    Build an interactive-style dashboard for the cleaned chocolate data.
    Requirements from the slide: at least 3 visuals, one slicer, one KPI
    card, formatting and a consistent theme.

What to find:
    1. KPI card: Total Revenue (the sample on slide 14 shows 513.98K).
    2. Line chart: Boxes (chocolate) shipped by month.
    3. Donut chart: Count of orders by country (slide 15 sample).
    4. Bar chart: Top 10 customers by revenue.
    5. Slicer: a COUNTRY setting at the top of the file. Change it to
       "United States", "Canada", etc. and run again - every visual updates,
       just like clicking a slicer in Power BI.

Step-by-step algorithm:
    Step 1: Load chocolate_clean.xlsx (runs q2 first if needed).
    Step 2: Apply the slicer: keep rows where Country == COUNTRY (or all).
    Step 3: Compute the KPI values (sum of revenue, orders, boxes).
    Step 4: Group by Month -> sum BoxesShipped (line chart).
    Step 5: Group by Country -> count OrderID (donut chart).
    Step 6: Group by CustomerName -> sum Revenue, top 10 (bar chart).
    Step 7: Arrange all visuals on one figure (report layout), one colour
            theme, clear titles and labels; save to charts/.

Lecturer note (reading the result):
    Dec 2024 and Jun 2025 are partial periods (Jun has only 1 order), so the
    big drop in June is NOT a real fall in demand. Always check the date
    range before telling a story from a trend line.
"""
from pathlib import Path
import subprocess, sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

COUNTRY = "All"        # <-- SLICER: "All", "United States", "United Kingdom", "Canada", "Germany"

HERE = Path(__file__).parent
(HERE / "charts").mkdir(exist_ok=True)
if not (HERE / "chocolate_clean.xlsx").exists():
    subprocess.run([sys.executable, str(HERE / "q2_clean_chocolate_data.py")],
                   check=True, capture_output=True)

df = pd.read_excel(HERE / "chocolate_clean.xlsx")                       # Step 1
if COUNTRY != "All":                                                    # Step 2
    df = df[df["Country"] == COUNTRY]

revenue, n_orders, boxes = df["Revenue"].sum(), df["OrderID"].nunique(), df["BoxesShipped"].sum()  # Step 3
by_month = df.groupby("Month")["BoxesShipped"].sum().sort_index()       # Step 4
by_country = df.groupby("Country")["OrderID"].count().sort_values(ascending=False)  # Step 5
top_cust = df.groupby("CustomerName")["Revenue"].sum().nlargest(10).sort_values()   # Step 6

MAIN, PALE = "#1b7f79", ["#1b7f79", "#3fa9a2", "#7cc9c3", "#b9e3df", "#e0f2f0"]
fig = plt.figure(figsize=(14, 8))                                       # Step 7
fig.suptitle(f"Chocolate Sales Dashboard  |  Country slicer: {COUNTRY}",
             fontsize=16, fontweight="bold")
gs = fig.add_gridspec(2, 3, height_ratios=[1, 2])

for i, (label, value) in enumerate([("Total Revenue", f"${revenue/1000:,.2f}K"),
                                    ("Orders", f"{n_orders}"),
                                    ("Boxes Shipped", f"{boxes:,}")]):
    ax = fig.add_subplot(gs[0, i]); ax.axis("off")
    ax.text(0.5, 0.55, value, ha="center", fontsize=28, fontweight="bold", color=MAIN)
    ax.text(0.5, 0.2, label, ha="center", fontsize=12, color="grey")

ax1 = fig.add_subplot(gs[1, 0])
ax1.plot(by_month.index, by_month.values, marker="o", color=MAIN)
ax1.set_title("Boxes shipped by month"); ax1.set_xlabel("Month"); ax1.set_ylabel("Boxes")
ax1.tick_params(axis="x", rotation=45)

ax2 = fig.add_subplot(gs[1, 1])
ax2.pie(by_country.values, labels=by_country.index, colors=PALE[:len(by_country)],
        autopct="%1.0f%%", wedgeprops=dict(width=0.4), startangle=90)
ax2.set_title("Count of orders by country")

ax3 = fig.add_subplot(gs[1, 2])
ax3.barh(top_cust.index, top_cust.values / 1000, color=MAIN)
ax3.set_title("Top 10 customers by revenue"); ax3.set_xlabel("Revenue ($K)")
ax3.tick_params(axis="y", labelsize=8)

fig.tight_layout()
out = HERE / "charts" / f"q4_chocolate_dashboard_{COUNTRY.replace(' ', '_')}.png"
fig.savefig(out, dpi=120)

print(f"Slicer = {COUNTRY}")
print(f"KPI  Total Revenue = ${revenue:,.2f} ({revenue/1000:.2f}K) | Orders = {n_orders} | Boxes = {boxes:,}")
print("\nBoxes shipped by month:"); print(by_month.to_string())
print("\nOrders by country:"); print(by_country.to_string())
print("\nTop 10 customers by revenue:"); print(top_cust.sort_values(ascending=False).round(2).to_string())
print(f"\nSaved dashboard: charts/{out.name}")

# ---------------- REAL OUTPUT (python q4_chocolate_dashboard.py) -------------
# Slicer = All
# KPI  Total Revenue = $513,977.47 (513.98K) | Orders = 200 | Boxes = 100,044
# 
# Boxes shipped by month:
# Month
# 2024-12    15588
# 2025-01    15329
# 2025-02    15925
# 2025-03    15144
# 2025-04    17826
# 2025-05    19454
# 2025-06      778
# 
# Orders by country:
# Country
# United States     106
# United Kingdom     42
# Germany            26
# Canada             26
# 
# Top 10 customers by revenue:
# CustomerName
# Guzman, Hoffman and Baldwin     23557.57
# Harrell LLC                     19220.37
# Morales-Jones                   18440.78
# Blair PLC                       18232.37
# Harris, Collins and Carney      17136.39
# Dyer, Potter and Mack           16842.87
# Hickman Ltd                     16399.24
# Henderson, Ramirez and Lewis    16329.37
# Ryan PLC                        16144.50
# Williams and Sons               16039.77
# 
# Saved dashboard: charts/q4_chocolate_dashboard_All.png
