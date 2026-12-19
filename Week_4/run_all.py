"""Run all three World Happiness questions in order."""
import runpy
from pathlib import Path
HERE = Path(__file__).parent
for f in ["q1_highest_lowest_vs_average.py",
          "q2_gdp_vs_happiness_life_expectancy.py",
          "q3_correlation_heatmap.py"]:
    print("=" * 60, "\n", f, "\n" + "=" * 60)
    runpy.run_path(str(HERE / f), run_name="__main__")
    print()
