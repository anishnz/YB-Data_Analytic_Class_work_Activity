"""
run_all.py – run every Week 2 question file in order.
Usage: python run_all.py
"""
import glob, os, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(here, "q*.py"))):
    print("=" * 80)
    print("RUNNING", os.path.basename(f))
    print("=" * 80)
    subprocess.run([sys.executable, f], cwd=here)
