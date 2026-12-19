"""
shop_data.py – shared data and helpers for the Week 2 question files.

The shop orders table comes from the Week 2 slides (slides 4 and 34).
Eight fictional orders. Standard is promised in 3 days, Express in 2 days.
O05 has no order value on the slide, so it is stored as NaN (missing).
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")            # save charts to files instead of opening windows
import matplotlib.pyplot as plt

pd.set_option("display.width", 120)

orders = pd.DataFrame({
    "order":         ["O01", "O02", "O03", "O04", "O05", "O06", "O07", "O08"],
    "method":        ["Standard", "Express", "Standard", "Express", "Standard", "Express", "Standard", "Express"],
    "items":         [1, 2, 3, 4, 2, 1, 4, 3],
    "value":         [12, 23, 31, 38, np.nan, 15, 42, 29],
    "delivery_days": [4, 1, 3, 2, 5, 2, 4, 1],
    "rating":        ["Fair", "Excellent", "Good", "Good", "Poor", "Good", "Fair", "Excellent"],
    "late":          ["Yes", "No", "No", "No", "Yes", "No", "Yes", "No"],
})

CHART_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "charts")


def save_chart(name):
    """Save the current chart to the charts folder and print where it went."""
    os.makedirs(CHART_DIR, exist_ok=True)
    path = os.path.join(CHART_DIR, name + ".png")
    plt.savefig(path, dpi=120, bbox_inches="tight")
    plt.close()
    print(f"[chart saved: charts/{name}.png]")


if __name__ == "__main__":
    print(orders)
