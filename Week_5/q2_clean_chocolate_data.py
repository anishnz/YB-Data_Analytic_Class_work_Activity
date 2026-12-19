"""
Week 5 - Activity 1 (Data Cleaning) - Q2: Clean the chocolate dataset
=====================================================================
Question:
    Clean the chocolate sales dataset so it is ready for reporting.
    Slide tasks: remove blank rows, rename columns, correct data types,
    filter invalid values. (Power Query steps: Rename -> Remove -> Change type
    -> Filter/transform -> Close & Apply.)

What to find:
    A clean table (orders joined to customers) and a log of what each step
    changed, saved as chocolate_clean.xlsx.

Step-by-step algorithm:
    Step 1: Load Customers and Orders.
    Step 2: Remove blank rows (dropna how="all") and duplicate rows.
    Step 3: Rename columns to short, clear names (no spaces).
    Step 4: Correct data types: date -> datetime, numbers -> numeric,
            Rush Shipment "Yes"/"No" -> True/False, trim text.
    Step 5: Standardise text: "U.S." -> "United States".
    Step 6: Filter invalid values: quantity or revenue <= 0, missing date,
            unknown customer.
    Step 7: Merge Orders with Customers (like a relationship in Model view).
    Step 8: Add a helper column Month and Revenue_per_Unit.
    Step 9: Save to chocolate_clean.xlsx and print a cleaning log.

Example (why Step 5 matters):
    Before cleaning, a chart of orders by country shows "United States" and
    "U.S." as two bars. The US share looks smaller than it really is.
"""
from pathlib import Path
import pandas as pd

HERE = Path(__file__).parent
FILE = HERE / "Customers-order-chocolate.xlsx"
OUT = HERE / "chocolate_clean.xlsx"
log = []

cust = pd.read_excel(FILE, sheet_name="Customers")             # Step 1
orders = pd.read_excel(FILE, sheet_name="Orders")
log.append(f"Loaded: Customers {cust.shape}, Orders {orders.shape}")

def remove_blank_and_duplicates(df, name):                      # Step 2
    before = len(df)
    df = df.dropna(how="all").drop_duplicates()
    log.append(f"{name}: removed {before - len(df)} blank/duplicate rows")
    return df

cust = remove_blank_and_duplicates(cust, "Customers")
orders = remove_blank_and_duplicates(orders, "Orders")

cust = cust.rename(columns={"Customer ID": "CustomerID",        # Step 3
                            "Customer Name": "CustomerName"})
orders = orders.rename(columns={"Order ID": "OrderID", "Customer ID": "CustomerID",
                                "Order Date": "OrderDate",
                                "Chocolate Shipped": "BoxesShipped",
                                "Rush Shipment": "RushShipment"})
log.append("Renamed columns (removed spaces, clearer names)")

for c in ("CustomerID", "CustomerName", "Country"):             # Step 4
    cust[c] = cust[c].astype(str).str.strip()
orders["OrderDate"] = pd.to_datetime(orders["OrderDate"], errors="coerce")
orders["BoxesShipped"] = pd.to_numeric(orders["BoxesShipped"], errors="coerce")
orders["Revenue"] = pd.to_numeric(orders["Revenue"], errors="coerce")
orders["RushShipment"] = orders["RushShipment"].astype(str).str.strip().str.lower().eq("yes")
log.append("Set types: OrderDate=datetime, BoxesShipped/Revenue=numeric, RushShipment=bool")

fix = {"U.S.": "United States", "US": "United States", "USA": "United States",  # Step 5
       "UK": "United Kingdom"}
n_fix = int(cust["Country"].isin(fix).sum())
cust["Country"] = cust["Country"].replace(fix)
log.append(f"Standardised {n_fix} country values (e.g. 'U.S.' -> 'United States')")

before = len(orders)                                            # Step 6
orders = orders[(orders["BoxesShipped"] > 0) & (orders["Revenue"] > 0)
                & orders["OrderDate"].notna()
                & orders["CustomerID"].isin(cust["CustomerID"])]
log.append(f"Filtered {before - len(orders)} invalid order rows")

clean = orders.merge(cust, on="CustomerID", how="left")         # Step 7
clean["Month"] = clean["OrderDate"].dt.to_period("M").astype(str)   # Step 8
clean["RevenuePerBox"] = (clean["Revenue"] / clean["BoxesShipped"]).round(2)

clean.to_excel(OUT, index=False)                                # Step 9
log.append(f"Saved {OUT.name}: {clean.shape[0]} rows x {clean.shape[1]} columns")

print("CLEANING LOG")
for i, line in enumerate(log, 1):
    print(f" {i}. {line}")
print("\nCountry values after cleaning:")
print(clean["Country"].value_counts().to_string())
print("\nFirst 5 clean rows:")
print(clean.head().to_string(index=False))
print("\nData types after cleaning:")
print(clean.dtypes.to_string())

# ---------------- REAL OUTPUT (python q2_clean_chocolate_data.py) ------------
# CLEANING LOG
#  1. Loaded: Customers (50, 3), Orders (200, 6)
#  2. Customers: removed 0 blank/duplicate rows
#  3. Orders: removed 0 blank/duplicate rows
#  4. Renamed columns (removed spaces, clearer names)
#  5. Set types: OrderDate=datetime, BoxesShipped/Revenue=numeric, RushShipment=bool
#  6. Standardised 10 country values (e.g. 'U.S.' -> 'United States')
#  7. Filtered 0 invalid order rows
#  8. Saved chocolate_clean.xlsx: 200 rows x 10 columns
# 
# Country values after cleaning:
# Country
# United States     106
# United Kingdom     42
# Canada             26
# Germany            26
# 
# First 5 clean rows:
#  OrderID CustomerID  OrderDate  BoxesShipped  Revenue  RushShipment                CustomerName       Country   Month  RevenuePerBox
# ORD-0001   CUST-019 2025-02-27           112  4542.45          True      Adams, Zuniga and Wong United States 2025-02          40.56
# ORD-0002   CUST-041 2025-01-21           445  1284.00          True                    Ryan PLC        Canada 2025-01           2.89
# ORD-0003   CUST-040 2025-04-26           870  2081.40          True Romero, Gonzalez and Brooks        Canada 2025-04           2.39
# ORD-0004   CUST-024 2025-01-19           280  3789.98          True               Morales-Jones United States 2025-01          13.54
# ORD-0005   CUST-037 2025-05-14           116  1182.55         False                 Smith-Bowen United States 2025-05          10.19
# 
# Data types after cleaning:
# OrderID                     str
# CustomerID                  str
# OrderDate        datetime64[us]
# BoxesShipped              int64
# Revenue                 float64
# RushShipment               bool
# CustomerName                str
# Country                     str
# Month                       str
# RevenuePerBox           float64
