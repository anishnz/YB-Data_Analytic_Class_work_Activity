"""
Week 5 - Q3: Basic DAX measures and KPI values (Python version)
===============================================================
Question:
    The slides show three DAX measures:
        Total Sales    = SUM(Sales[Amount])
        Average Profit = AVERAGE(Sales[Profit])
        Profit Margin  = DIVIDE([Profit], [Sales])
    Calculate the same measures in Python for the Retail Sales dataset, and
    the KPI values for the cleaned chocolate dataset.

What to find:
    Retail: Total Sales, Total Profit, Average Profit, Profit Margin (overall
            and by Product Category and Region).
    Chocolate: Total Revenue, Total Boxes, Number of Orders, Average Order
            Value, % Rush orders.

Step-by-step algorithm:
    Step 1: Load Retail_Sales_sample-Dataset.xlsx and chocolate_clean.xlsx
            (run q2 first; this file runs it for you if needed).
    Step 2: SUM  -> df["col"].sum();  AVERAGE -> df["col"].mean().
    Step 3: DIVIDE(a, b) -> a / b, but return 0 when b is 0 (DIVIDE is safe
            division; plain "/" in DAX gives an error on divide-by-zero).
    Step 4: A DAX measure changes with the filter context (slicer, row of a
            table). In pandas this is groupby(): one result per group.
    Step 5: Print the results as a small report.

Lecturer example:
    If a slicer selects Region = "West", Power BI re-calculates Total Sales
    only for West rows. groupby("Region") shows all regions at once.
"""
from pathlib import Path
import subprocess, sys
import pandas as pd

HERE = Path(__file__).parent
if not (HERE / "chocolate_clean.xlsx").exists():
    subprocess.run([sys.executable, str(HERE / "q2_clean_chocolate_data.py")],
                   check=True, capture_output=True)

retail = pd.read_excel(HERE / "Retail_Sales_sample-Dataset.xlsx")       # Step 1
choc = pd.read_excel(HERE / "chocolate_clean.xlsx")


def divide(a, b, alternate=0.0):                                         # Step 3
    """Python copy of DAX DIVIDE(numerator, denominator, [alternate])."""
    return a / b if b else alternate


total_sales = retail["Sales Amount"].sum()                               # Step 2
total_profit = retail["Profit"].sum()
avg_profit = retail["Profit"].mean()
margin = divide(total_profit, total_sales)

print("RETAIL SALES - DAX measures")
print(f"  Total Sales    = SUM(Sales[Amount])       = ${total_sales:,.2f}")
print(f"  Total Profit   = SUM(Sales[Profit])       = ${total_profit:,.2f}")
print(f"  Average Profit = AVERAGE(Sales[Profit])   = ${avg_profit:,.2f}")
print(f"  Profit Margin  = DIVIDE([Profit],[Sales]) = {margin:.2%}\n")

for col in ("Product Category", "Region"):                               # Step 4
    g = retail.groupby(col).agg(Total_Sales=("Sales Amount", "sum"),
                                Total_Profit=("Profit", "sum"),
                                Avg_Profit=("Profit", "mean"))
    g["Profit_Margin_%"] = (g["Total_Profit"] / g["Total_Sales"] * 100)
    print(f"Measures by {col} (filter context):")
    print(g.round(2).sort_values("Total_Sales", ascending=False).to_string(), "\n")

print("CHOCOLATE (clean) - KPI cards")                                   # Step 5
print(f"  Total Revenue        = ${choc['Revenue'].sum():,.2f}")
print(f"  Total Boxes Shipped  = {choc['BoxesShipped'].sum():,}")
print(f"  Number of Orders     = {choc['OrderID'].nunique()}")
print(f"  Average Order Value  = ${divide(choc['Revenue'].sum(), len(choc)):,.2f}")
print(f"  Rush orders          = {choc['RushShipment'].mean():.1%}")

# ---------------- REAL OUTPUT (python q3_dax_measures_kpis.py) ---------------
# RETAIL SALES - DAX measures
#   Total Sales    = SUM(Sales[Amount])       = $50,967.84
#   Total Profit   = SUM(Sales[Profit])       = $8,557.71
#   Average Profit = AVERAGE(Sales[Profit])   = $85.58
#   Profit Margin  = DIVIDE([Profit],[Sales]) = 16.79%
# 
# Measures by Product Category (filter context):
#                   Total_Sales  Total_Profit  Avg_Profit  Profit_Margin_%
# Product Category                                                        
# Clothing             21557.56       3342.44       81.52            15.50
# Electronics          19395.59       3661.88      104.63            18.88
# Furniture            10014.69       1553.39       64.72            15.51 
# 
# Measures by Region (filter context):
#         Total_Sales  Total_Profit  Avg_Profit  Profit_Margin_%
# Region                                                        
# West       16362.25       2894.98       93.39            17.69
# North      15668.49       2643.63       97.91            16.87
# East        9883.93       1668.34       79.44            16.88
# South       9053.17       1350.76       64.32            14.92 
# 
# CHOCOLATE (clean) - KPI cards
#   Total Revenue        = $513,977.47
#   Total Boxes Shipped  = 100,044
#   Number of Orders     = 200
#   Average Order Value  = $2,569.89
#   Rush orders          = 55.5%
