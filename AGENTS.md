# Agent guide
- Structure: puzzle/ (logic), main.py (CLI), app.py (UI), benchmark.py, tests/.
- Grids are flat lists of 81 ints (0 = blank); 8-puzzle states are tuples of 9.
- Keep solver logic out of the UI. PEP 8 names, short functions.
- Run `python -m pytest -q` before committing. Do not edit results by hand.
