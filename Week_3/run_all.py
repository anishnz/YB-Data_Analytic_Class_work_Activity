"""Run every question file in this folder, in order."""
import pathlib
import runpy

here = pathlib.Path(__file__).parent
for f in sorted(here.glob("q*.py")):
    print("=" * 60)
    print(f.name)
    print("=" * 60)
    runpy.run_path(str(f))
    print()
