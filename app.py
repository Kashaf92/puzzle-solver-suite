import random, time
import streamlit as st
from puzzle import sudoku, eight
from puzzle.hints import hint, cell

st.set_page_config(page_title="Puzzle Arena", page_icon="🧩")
S = st.session_state
THEMES = {"🌌 Galaxy": ("#0f0c29", "#302b63", "#f9d423"),
          "🌊 Ocean": ("#021b79", "#0575e6", "#5efce8"),
          "🌅 Sunset": ("#42275a", "#a83279", "#ffd166"),
          "🌿 Forest": ("#0b3d2e", "#1d7a5a", "#d4fc79")}
LEVELS = {"Easy": 40, "Medium": 32, "Hard": 26}

def go(name):
    S.page = name

def new_game():
    givens = sudoku.generate(LEVELS[S.get("level", "Easy")], random.randrange(10**6))
    S.update(givens=givens, g=givens[:], sol=sudoku.solve_csp(givens)[0], sel=None,
             score=0, lives=3, hints=3, start=time.time(), end=None, solver=False,
             msg="Click an empty box, then pick a number.")

def select(i):
    S.sel = i

def finish():
    if S.g == S.sol and not S.end:
        S.end = time.time()
        S.score += S.lives * 20
        S.msg = "🏆 You won! Lives bonus added."

def play(v):
    i = S.sel
    if i is None or S.g[i] or not S.lives:
        return
    if S.sol[i] == v:
        S.g[i] = v
        S.score += 10
        S.msg = "✅ Correct! +10"
        finish()
    else:
        S.lives -= 1
        S.score -= 5
        S.msg = "❌ Wrong number!" if S.lives else "💀 Game over. Start a new game."

def use_hint():
    if not S.hints or not S.lives:
        return
    h = hint(S.g)
    if not h:
        S.msg = "No simple hint here."
        return
    i, v, why = h
    S.g[i], S.sel = v, i
    S.hints -= 1
    S.score -= 5
    S.msg = f"💡 {cell(i)} = {v}. {why}"
    finish()

def auto_solve():
    _, S.nodes = sudoku.solve_csp(S.givens)
    S.g, S.solver, S.end = S.sol[:], True, time.time()
    S.msg = f"🤖 AI solved it, exploring {S.nodes} nodes."

THEMES = {"Indigo": ("#1e1b4b", "#2d2a5a", "#7c6cff"), "Ocean": ("#062c43", "#0b4263", "#14b8d4"), "Berry": ("#3b0a35", "#571449", "#ec4899")}
st.sidebar.markdown('<div class="profile"><div class="avatar">🧩</div><b>Puzzle Arena</b><br><small>AI Game Studio</small></div>', unsafe_allow_html=True)
page = st.sidebar.radio("Menu", ["🏠 How to play", "🔢 Sudoku", "🎯 Slide Puzzle", "🎬 AI Demo"], key="page")
st.sidebar.radio("Sudoku difficulty", list(LEVELS), key="level", on_change=new_game)
base, panel, accent = THEMES[st.sidebar.selectbox("🎨 Theme", list(THEMES))]
st.sidebar.markdown('<div class="team"><b>🤖 How the AI thinks</b><br><small>CSP · Logic hints · A* search</small></div>', unsafe_allow_html=True)
if "g" not in S:
    new_game()

peers = set()
if S.sel is not None:
    peers = sudoku.PEERS[S.sel]
tint = ",".join(f".st-key-c{i} button" for i in peers) or ".none"
bold = ",".join(f".st-key-c{i} button p" for i in range(81) if S.givens[i]) or ".none"
st.markdown(f"""<style>
.stApp {{background:radial-gradient(circle at 10% 10%,#ec489977,transparent 40%),radial-gradient(circle at 90% 20%,#06b6d477,transparent 40%),radial-gradient(circle at 50% 100%,#f59e0b66,transparent 45%),{base}}}
[data-testid="stHeader"] {{background:transparent}}
.profile {{text-align:center;margin-bottom:18px}}
.avatar {{width:84px;height:84px;margin:0 auto 8px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:40px;background:linear-gradient(135deg,{accent},#f59e0b)}}
[data-testid="stSidebar"] [role="radiogroup"] label {{width:100%;padding:8px 12px;border-radius:12px;border-left:4px solid transparent}}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked), [data-testid="stSidebar"] [role="radiogroup"] label:hover {{background:#ffffff1a;border-left-color:{accent}}}
[data-testid="stSidebar"] [data-baseweb="select"] * {{color:#172033}}
.team {{margin-top:20px;padding:18px;border-radius:18px;text-align:center;background:linear-gradient(135deg,{accent},#0003)}}
.demo {{margin:auto;border-collapse:collapse;background:#fff}}
.demo td {{width:38px;height:38px;text-align:center;border:1px solid #cbd5e1;color:#111827;font-weight:700}}
.demo td.ai {{background:{accent};color:#fff}}
.demo td:nth-child(3n) {{border-right:3px solid #334155}}
.demo tr:nth-child(3n) td {{border-bottom:3px solid #334155}}
.card {{text-align:center;margin-bottom:8px}}
.icon {{width:110px;height:110px;margin:0 auto 8px;border-radius:50%;background:#fff;border:6px solid;display:flex;align-items:center;justify-content:center;font-size:52px;box-shadow:0 8px 24px #0006}}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp li,.stApp label,[data-testid="stMetricValue"] {{color:#fff}}
[data-testid="stSidebar"] {{background:{panel};border-radius:0 28px 28px 0;box-shadow:8px 0 30px #0007}}
.block-container {{max-width:600px}}
.stButton button {{width:100%;min-height:46px;padding:0;background:#fff;border:1px solid #cbd5e1;border-radius:6px}}
.stButton button:hover {{border-color:#2563eb;background:#eff6ff}}
.stButton button p {{color:#2563eb;font-size:19px;font-weight:600}}
{bold} {{color:#111827 !important;font-weight:800 !important}}
{tint} {{background:#e3ecfd}}
.stButton button[kind="primary"] {{background:#2563eb}}
.stButton button[kind="primary"] p {{color:#fff !important}}
[data-testid="stHorizontalBlock"] {{flex-wrap:nowrap;gap:3px}}
[data-testid="stColumn"] {{min-width:0 !important}}
.st-key-board {{gap:3px;background:#334155;padding:6px;border-radius:10px}}
.st-key-board [data-testid="stColumn"]:nth-child(3),.st-key-board [data-testid="stColumn"]:nth-child(6) {{margin-right:5px}}
.st-key-row2,.st-key-row5 {{margin-bottom:5px}}
</style>""", unsafe_allow_html=True)

if page == "🏠 How to play":
    st.title("Puzzle Arena")
    st.write("Pick a game, train your brain and challenge the AI.")
    cards = [("🔢", "#ec4899", "Sudoku", "🔢 Sudoku"), ("🧩", "#06b6d4", "Slide Puzzle", "🎯 Slide Puzzle")]
    for col, (icon, colour, name, target) in zip(st.columns(2), cards):
        col.markdown(f'<div class="card"><div class="icon" style="border-color:{colour}">{icon}</div><b>{name}</b></div>', unsafe_allow_html=True)
        col.button(f"▶ Play {name}", key=f"go{name}", on_click=go, args=(target,))
    st.header("How to play")
    st.subheader("🔢 Sudoku")
    st.markdown("""
**Goal:** every row, column and 3×3 box must contain 1 to 9, with no repeats.

1. Click an **empty box**. It turns blue.
2. Click a **number** below the board.
3. Correct gives **+10**. Wrong costs **5 points and 1 life**.

Stuck? **Hint** fills one box and explains why. **AI Solve** finishes the puzzle.""")
    st.subheader("🎯 Slide Puzzle")
    st.markdown("Click a tile beside the empty space to move it. Arrange **1 to 8** in order, with the space last.")

if page == "🔢 Sudoku":
    st.title("Sudoku")
    st.caption("① Click an empty box  ② Pick a number below  ③ Fill the whole board")
    a, b, c, d = st.columns(4)
    a.metric("⭐ Score", S.score)
    b.metric("❤️ Lives", S.lives)
    c.metric("💡 Hints", S.hints)
    d.metric("⏱️ Seconds", int((S.end or time.time()) - S.start))
    filled = sum(map(bool, S.g))
    st.progress(filled/81, f"{filled}/81 filled")
    st.info(S.msg)
    with st.container(key="board"):
        for r in range(9):
            with st.container(key=f"row{r}"):
                for col, i in zip(st.columns(9), range(9*r, 9*r+9)):
                    col.button(str(S.g[i] or " "), key=f"c{i}", on_click=select, args=(i,),
                               type="primary" if i == S.sel else "secondary")
    st.write("**Pick a number**")
    for v, col in enumerate(st.columns(9), 1):
        col.button(str(v), key=f"n{v}", on_click=play, args=(v,))
    a, b, c = st.columns(3)
    a.button("💡 Hint", on_click=use_hint)
    b.button("🤖 AI Solve", on_click=auto_solve)
    c.button("✨ New game", on_click=new_game)
    if S.g == S.sol and not S.solver:
        st.balloons()

def slide(i):
    z = S.tiles.index(0)
    if abs(i//3 - z//3) + abs(i%3 - z%3) == 1:
        t = list(S.tiles)
        t[z], t[i] = t[i], 0
        S.tiles = tuple(t)
        S.moves += 1

def shuffle():
    S.tiles = eight.scramble(20, random.randrange(10**6))
    S.moves = 0
    S.best = len(eight.astar(S.tiles)[0]) - 1

def ai_move():
    path, _ = eight.astar(S.tiles)
    if len(path) > 1:
        S.tiles = path[1]
        S.moves += 1

if page == "🎯 Slide Puzzle":
    st.title("Slide Puzzle")
    if "tiles" not in S:
        shuffle()
    st.write("Click a tile next to the gap. Order them 1 to 8. Can you match the AI?")
    a, b = st.columns(2)
    a.metric("Your moves", S.moves)
    b.metric("AI best (A*)", S.best)
    for r in range(3):
        for col, i in zip(st.columns([2,1,1,1,2])[1:4], range(3*r, 3*r+3)):
            col.button(str(S.tiles[i] or " "), key=f"t{i}", on_click=slide, args=(i,))
    a, b = st.columns(2)
    a.button("🔀 Shuffle", on_click=shuffle)
    b.button("🧠 AI move", on_click=ai_move)
    if S.tiles == eight.GOAL:
        st.success(f"🎉 Solved in {S.moves} moves!")

def draw(box, grid, givens):
    rows = "".join("<tr>" + "".join(f'<td class="{"ai" if grid[i] and not givens[i] else ""}">{grid[i] or ""}</td>' for i in range(9*r, 9*r+9)) + "</tr>" for r in range(9))
    box.markdown(f'<table class="demo">{rows}</table>', unsafe_allow_html=True)

if page == "🎬 AI Demo":
    st.title("Watch the AI play")
    st.write("The AI fills the most restricted box first (MRV). Dead ends are not shown.")
    if st.button("▶ Play demo"):
        givens = sudoku.generate(40, 5)
        solution = sudoku.solve_csp(givens)[0]
        grid, box, note = givens[:], st.empty(), st.empty()
        while 0 in grid:
            i = min((k for k in range(81) if not grid[k]), key=lambda k: len(sudoku.candidates(grid, k)))
            note.info(f"{cell(i)}: {len(sudoku.candidates(grid, i))} possible digit(s), placing {solution[i]}")
            grid[i] = solution[i]
            draw(box, grid, givens)
            time.sleep(0.3)
        note.success("Solved!")