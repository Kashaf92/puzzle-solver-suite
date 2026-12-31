# Flow
```mermaid
flowchart LR
  U[CLI / Streamlit] --> V[Parse and validate]
  V --> S[CSP solver]
  V --> H[Logic hints]
  V --> E[8-puzzle BFS / A*]
  S --> O[Output]
  H --> O
  E --> O
  B[benchmark.py] --> S & E
  B --> R[results/benchmark.csv]
```
| Course topic | File | Evidence |
|---|---|---|
| CSP (MRV, forward checking) | puzzle/sudoku.py | test_solvers, benchmark |
| Uninformed and informed search | puzzle/eight.py | test_search_optimal |
| Logic and inference | puzzle/hints.py | test_hint_is_correct |
