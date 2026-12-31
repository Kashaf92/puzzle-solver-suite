import argparse
from puzzle import sudoku, eight
from puzzle.hints import hint, cell

p = argparse.ArgumentParser(description="Puzzle Solver Suite")
p.add_argument("command", choices=["solve", "hint", "eight"])
p.add_argument("puzzle", help="81-char Sudoku, or 9 digits for the 8-puzzle (0 = blank)")
a = p.parse_args()
try:
    if a.command == "eight":
        start = tuple(map(int, a.puzzle))
        for name, fn in [("BFS", eight.bfs), ("A* misplaced", lambda s: eight.astar(s, eight.misplaced)), ("A* manhattan", eight.astar)]:
            path, n = fn(start)
            print(f"{name:13} moves={len(path)-1} expanded={n}")
        print("Path:", " -> ".join("".join(map(str, s)) for s in path))
    else:
        g = sudoku.parse(a.puzzle)
        solution, nodes = sudoku.solve_csp(g)
        if not solution:
            print("No solution exists")
        elif a.command == "solve":
            print(sudoku.show(solution), f"\nNodes explored: {nodes}")
        else:
            h = hint(g)
            print(f"{cell(h[0])} = {h[1]}. {h[2]}" if h else "No single-step logical hint; a harder technique is needed.")
except ValueError as e:
    raise SystemExit(f"Error: {e}")
