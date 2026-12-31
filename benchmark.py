import csv, time
from statistics import mean
from puzzle import sudoku, eight

def run(fn, puzzles):
    nodes, times, solved = [], [], 0
    for p in puzzles:
        t = time.perf_counter()
        result, n = fn(p)
        times.append((time.perf_counter()-t)*1000)
        nodes.append(n)
        solved += result is not None
    return f"{solved}/{len(puzzles)}", round(mean(nodes), 1), round(mean(times), 2)

rows = [("puzzle", "level", "method", "solved", "mean_nodes", "mean_ms")]
for level, clues in [("easy", 40), ("medium", 32), ("hard", 26)]:
    ps = [sudoku.generate(clues, s) for s in range(10)]
    for name, fn in [("naive", sudoku.solve_naive), ("csp", sudoku.solve_csp), ("ortools", sudoku.solve_ortools)]:
        rows.append(("sudoku", level, name, *run(fn, ps)))
for moves in (8, 16, 24):
    ps = [eight.scramble(moves, s) for s in range(10)]
    for name, fn in [("bfs", eight.bfs), ("astar_misplaced", lambda s: eight.astar(s, eight.misplaced)), ("astar_manhattan", eight.astar)]:
        rows.append(("8-puzzle", f"{moves}-scramble", name, *run(fn, ps)))
with open("results/benchmark.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
for r in rows:
    print(*r, sep=" | ")
