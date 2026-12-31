# Puzzle Solver Suite (CCP C02)
**Problem:** learners get stuck on puzzles and a bare answer teaches nothing. This tool solves them, explains the next step and compares search methods.

**Features:** Sudoku solving (naive, CSP, OR-Tools), explained hints, 8-puzzle (BFS, A*), benchmark, CLI and web UI.
**Stack:** Python 3.10+, OR-Tools, Streamlit, pytest.

## Run
    pip install -r requirements.txt
    python main.py solve  <81 chars>
    python main.py hint   <81 chars>
    python main.py eight  123405786
    streamlit run app.py
    python -m pytest -q
    python benchmark.py
Sample input is in `samples/`. No API keys or environment variables are needed, so there is no `.env.example`.
See FLOW.md for architecture and docs/RESULTS.md for evaluation.
