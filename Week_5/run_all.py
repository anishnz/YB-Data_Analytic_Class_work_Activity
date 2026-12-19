"""Run every Week 5 question in order (q2 must run before q3 and q4)."""
from pathlib import Path
import subprocess, sys

HERE = Path(__file__).parent
for f in sorted(HERE.glob("q*.py")):
    print("=" * 70, f"\n{f.name}\n" + "=" * 70, flush=True)
    subprocess.run([sys.executable, str(f)], check=True, cwd=HERE)
