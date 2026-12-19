"""
MSE 803 Data Analytics – Week 2
Q1 (Slide 2) – Is one busy Tuesday a trend?
Topic: Statistics – statistical thinking

QUESTION
Tuesday had 90 orders. The four Tuesdays before had 52, 88, 56 and 89. Should we tell
the team that orders are rising?

WHAT TO FIND
Whether 90 orders on one Tuesday shows a real upward trend.

STEP-BY-STEP ALGORITHM
1. Store the five Tuesday order counts in a pandas Series.
2. Take the first four weeks as the 'earlier' weeks.
3. Calculate the mean and the range (min to max) of the earlier weeks.
4. Subtract the earlier maximum from this week's value.
5. Draw a line chart of all five weeks.
6. Decide: is this week far outside the normal range? If not, it is not a trend.

HOW TO RUN
    python q01_trend_check_busy_tuesday.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from shop_data import orders, save_chart


# ---------------- CODE ----------------
tuesdays = pd.Series([52, 88, 56, 89, 90], index=["Wk1","Wk2","Wk3","Wk4","Wk5 (this week)"])
earlier = tuesdays.iloc[:4]
print("Mean of earlier 4 Tuesdays:", earlier.mean())
print("Range of earlier 4 Tuesdays:", earlier.min(), "to", earlier.max())
print("This week minus earlier max:", tuesdays.iloc[-1] - earlier.max())

tuesdays.plot(marker="o", title="Orders on Tuesdays")
plt.ylabel("Orders"); plt.ylim(0, 100); save_chart("q01_trend_check_busy_tuesday" + ("" if 1 == 1 else "_1"))

# ---------------- OUTPUT (real result from running this file) ----------------
# Mean of earlier 4 Tuesdays: 71.25
# Range of earlier 4 Tuesdays: 52 to 89
# This week minus earlier max: 1
# [chart saved: charts/q01_trend_check_busy_tuesday.png]

# ---------------- EXPLANATION ----------------
# The earlier weeks average about 71 orders, but they jump up and down (52, 88, 56, 89).
# This week's 90 is only 1 order more than week 4. The chart shows a "high, low, high,
# low" pattern, not a steady rise. So one busy day is not strong evidence of a trend. We
# need more weeks of data before we tell the team that demand is rising.
