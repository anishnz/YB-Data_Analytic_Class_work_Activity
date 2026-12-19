import pandas as pd

# Original sales data (sales are in $k)
sales = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales_k": [80, 85, 82, 95, 110, 130],
})

# 1. Number of products sold each month
units_sold = [400, 425, 410, 380, 500, 520]
sales["units_sold"] = units_sold

# Calculate average sales
average = sales["sales_k"].mean()

# Find the highest sales value
highest_sales = sales["sales_k"].max()

# Find the month with the highest sales
highest_index = sales["sales_k"].idxmax()
highest_month = sales.loc[highest_index, "month"]

# 2. Find the month with the least sales
lowest_sales = sales["sales_k"].min()
lowest_index = sales["sales_k"].idxmin()
lowest_month = sales.loc[lowest_index, "month"]

# 3. Calculate total sales for all 6 months
total_sales = sales["sales_k"].sum()

# 4. Calculate average selling price per product for each month
sales["average_price"] = (
    sales["sales_k"] * 1000 / sales["units_sold"]
)

# Display results
print("=" * 40)
print("       SALES ANALYSIS REPORT")
print("=" * 40)

print(f"Average sales ($k): {average:.2f}")
print(f"Highest sales ($k): {highest_sales}")
print(f"Highest-sales month: {highest_month}")
print(f"Lowest-sales month: {lowest_month} (${lowest_sales}k)")
print(f"Total sales for 6 months: ${total_sales}k")

print("-" * 40)
print("Average price per product for each month:")

for _, row in sales.iterrows():
    print(f"{row['month']}: ${row['average_price']:.2f}")

print("=" * 40)