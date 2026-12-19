"""
Week 5 - Activity 1 (Data Cleaning) - Q1: Inspect the messy chocolate dataset
==============================================================================
Question:
    Before we clean anything, look at the chocolate sales workbook
    (Customers-order-chocolate.xlsx). What problems does it have?

What to find:
    1. Size of each sheet (rows x columns) and the data type of each column.
    2. Blank rows / missing values and duplicate rows.
    3. Inconsistent text values (for example, two spellings of one country).
    4. Invalid numbers (zero or negative chocolate or revenue).
    5. Orders whose Customer ID does not exist in the Customers sheet.
    6. The date range (are there months outside the normal period?).

Step-by-step algorithm:
    Step 1: Load both sheets with pandas.read_excel(sheet_name=None).
    Step 2: Print shape and dtypes (Power BI: "Data view" + column type icons).
    Step 3: Count nulls with isna().sum() and duplicates with duplicated().sum().
    Step 4: Use value_counts() on Country to spot spelling differences.
    Step 5: Count rows where Chocolate Shipped <= 0 or Revenue <= 0.
    Step 6: Check every Orders.Customer ID is in Customers.Customer ID.
    Step 7: Print the min/max Order Date and orders per month.

Lecturer note:
    In Power BI you do this in Power Query with View > Column quality,
    Column distribution and Column profile. "Inspect first, clean second."
"""
from pathlib import Path
import pandas as pd

FILE = Path(__file__).parent / "Customers-order-chocolate.xlsx"

sheets = pd.read_excel(FILE, sheet_name=None)          # Step 1
cust, orders = sheets["Customers"], sheets["Orders"]

for name, df in sheets.items():                          # Step 2-3
    print(f"--- Sheet: {name} ---  shape = {df.shape}")
    print(df.dtypes.to_string())
    print("Missing values per column:", df.isna().sum().to_dict())
    print("Fully blank rows:", int(df.isna().all(axis=1).sum()))
    print("Duplicate rows:", int(df.duplicated().sum()), "\n")

print("Country spellings (Step 4):")                     # Step 4
print(cust["Country"].value_counts().to_string(), "\n")

bad = orders[(orders["Chocolate Shipped"] <= 0) | (orders["Revenue"] <= 0)]
print("Invalid (<= 0) quantity or revenue rows:", len(bad))   # Step 5

unknown = ~orders["Customer ID"].isin(cust["Customer ID"])    # Step 6
print("Orders with unknown Customer ID:", int(unknown.sum()))

d = orders["Order Date"]                                      # Step 7
print("Date range:", d.min().date(), "to", d.max().date())
print("Orders per month:")
print(d.dt.to_period("M").value_counts().sort_index().to_string())

# ---------------- REAL OUTPUT (python q1_inspect_chocolate_data.py) ----------
# (pasted below after running)
# --- Sheet: Customers ---  shape = (50, 3)
# Customer ID      str
# Customer Name    str
# Country          str
# Missing values per column: {'Customer ID': 0, 'Customer Name': 0, 'Country': 0}
# Fully blank rows: 0
# Duplicate rows: 0 
# 
# --- Sheet: Orders ---  shape = (200, 6)
# Order ID                        str
# Customer ID                     str
# Order Date           datetime64[us]
# Chocolate Shipped             int64
# Revenue                     float64
# Rush Shipment                   str
# Missing values per column: {'Order ID': 0, 'Customer ID': 0, 'Order Date': 0, 'Chocolate Shipped': 0, 'Revenue': 0, 'Rush Shipment': 0}
# Fully blank rows: 0
# Duplicate rows: 0 
# 
# Country spellings (Step 4):
# Country
# United States     15
# U.S.              10
# United Kingdom    10
# Canada             8
# Germany            7 
# 
# Invalid (<= 0) quantity or revenue rows: 0
# Orders with unknown Customer ID: 0
# Date range: 2024-12-03 to 2025-06-02
# Orders per month:
# Order Date
# 2024-12    33
# 2025-01    34
# 2025-02    33
# 2025-03    30
# 2025-04    37
# 2025-05    32
# 2025-06     1
# Freq: M
