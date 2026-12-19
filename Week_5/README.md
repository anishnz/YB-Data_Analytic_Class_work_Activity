# Week_5 – Data Cleaning and Visualisation (Power BI steps in Python)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_5/Week_5_Colab.ipynb)

## Notes
Clean the chocolate orders data, build DAX-style measures and KPI cards, and make two dashboards.

**Data:** `Customers-order-chocolate.xlsx`, `Retail_Sales_sample-Dataset.xlsx`, `chocolate_clean.xlsx` (made by q2).

## How to run
```bash
cd Week_5
pip install -r ../requirements.txt
python run_all.py
```
Or click the **Open in Colab** badge and choose *Runtime → Run all*.

## Questions

### 1. `q1_inspect_chocolate_data.py`
**Question:** Before we clean anything, look at the chocolate sales workbook
(Customers-order-chocolate.xlsx). What problems does it have?

**What to find:**
```
1. Size of each sheet (rows x columns) and the data type of each column.
2. Blank rows / missing values and duplicate rows.
3. Inconsistent text values (for example, two spellings of one country).
4. Invalid numbers (zero or negative chocolate or revenue).
5. Orders whose Customer ID does not exist in the Customers sheet.
6. The date range (are there months outside the normal period?).
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Orders with unknown Customer ID: 0
Date range: 2024-12-03 to 2025-06-02
Orders per month:
Order Date
2024-12    33
2025-01    34
2025-02    33
2025-03    30
2025-04    37
2025-05    32
2025-06     1
Freq: M
```

### 2. `q2_clean_chocolate_data.py`
**Question:** Clean the chocolate sales dataset so it is ready for reporting.
Slide tasks: remove blank rows, rename columns, correct data types,
filter invalid values. (Power Query steps: Rename -> Remove -> Change type
-> Filter/transform -> Close & Apply.)

**What to find:**
```
A clean table (orders joined to customers) and a log of what each step
changed, saved as chocolate_clean.xlsx.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```

Data types after cleaning:
OrderID                     str
CustomerID                  str
OrderDate        datetime64[us]
BoxesShipped              int64
Revenue                 float64
RushShipment               bool
CustomerName                str
Country                     str
Month                       str
RevenuePerBox           float64
```

### 3. `q3_dax_measures_kpis.py`
**Question:** The slides show three DAX measures:
Total Sales    = SUM(Sales[Amount])
Average Profit = AVERAGE(Sales[Profit])
Profit Margin  = DIVIDE([Profit], [Sales])
Calculate the same measures in Python for the Retail Sales dataset, and
the KPI values for the cleaned chocolate dataset.

**What to find:**
```
Retail: Total Sales, Total Profit, Average Profit, Profit Margin (overall
and by Product Category and Region).
Chocolate: Total Revenue, Total Boxes, Number of Orders, Average Order
Value, % Rush orders.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Region                                                        
West       16362.25       2894.98       93.39            17.69
North      15668.49       2643.63       97.91            16.87
East        9883.93       1668.34       79.44            16.88
South       9053.17       1350.76       64.32            14.92 

CHOCOLATE (clean) - KPI cards
  Total Revenue        = $513,977.47
  Total Boxes Shipped  = 100,044
  Number of Orders     = 200
  Average Order Value  = $2,569.89
  Rush orders          = 55.5%
```

### 4. `q4_chocolate_dashboard.py`
**Question:** Build an interactive-style dashboard for the cleaned chocolate data.
Requirements from the slide: at least 3 visuals, one slicer, one KPI
card, formatting and a consistent theme.

**What to find:**
```
1. KPI card: Total Revenue (the sample on slide 14 shows 513.98K).
2. Line chart: Boxes (chocolate) shipped by month.
3. Donut chart: Count of orders by country (slide 15 sample).
4. Bar chart: Top 10 customers by revenue.
5. Slicer: a COUNTRY setting at the top of the file. Change it to
"United States", "Canada", etc. and run again - every visual updates,
just like clicking a slicer in Power BI.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
Guzman, Hoffman and Baldwin     23557.57
Harrell LLC                     19220.37
Morales-Jones                   18440.78
Blair PLC                       18232.37
Harris, Collins and Carney      17136.39
Dyer, Potter and Mack           16842.87
Hickman Ltd                     16399.24
Henderson, Ramirez and Lewis    16329.37
Ryan PLC                        16144.50
Williams and Sons               16039.77

Saved dashboard: charts/q4_chocolate_dashboard_All.png
```

### 5. `q5_retail_sales_dashboard.py`
**Question:** Using Retail_Sales_sample-Dataset.xlsx, build a dashboard that answers:
a) Which product category and region bring the most sales and profit?
b) How do sales change month by month?
c) Does a bigger discount mean lower profit?
Include KPI cards and a REGION slicer.

**What to find:**
```
KPI cards (Total Sales, Total Profit, Profit Margin), sales by category,
profit by region, monthly sales trend, discount-vs-profit scatter with
the correlation coefficient r.
```

**Steps:** read the step-by-step algorithm in the file's top comment, then run it.

**Output (last lines):**
```
North    2643.63
East     1668.34
South    1350.76

Sales by month:
Order Date
2025-01    16575.26
2025-02    12834.98
2025-03    21557.60

Correlation Discount vs Profit: r = 0.025
Saved dashboard: charts/q5_retail_dashboard_All.png
```

## Charts
![q4_chocolate_dashboard_All](charts/q4_chocolate_dashboard_All.png)
![q5_retail_dashboard_All](charts/q5_retail_dashboard_All.png)
