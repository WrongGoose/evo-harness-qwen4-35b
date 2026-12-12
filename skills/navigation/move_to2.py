"""move_to2 (defensive)

BFS navigation that survives any map. Uses get_map_data() with .get() guards, treats grass/ledge/door/sign/item tiles as walkable, auto-clears battle text with A batches, detects stuck. Args: {x, y, max_moves=60}. Returns {arrived, moves, final_pos, error?}.

effectiveness: medium
"""
import re
from collections import deque

tx, ty = args.get('x'), args.get('y')
max_iter = args.get('max_moves', 60)
WALK = set('.~IDO!?G*↓←→↑B=TU')
WALK.discard('G')

def get_ctx(st):
    t = st.get('state_text', '') or ''
    m = re.search(r'Game State:\s*(\w+)', t)
    return m.group(1) if m else 'unknown'

def bfs(grid, sx, sy, ttx, tty):
    h = len(grid)
    w = len(grid[0]) if h else 0
    if not (0 <= ttx < w and 0 <= tty < h):
        return None
    dq = deque([(sx, sy)])
    prev = {(sx, sy): None}
    while dq:
        x, y = dq.popleft()
        if (x, y) == (ttx, tty):
            path = []
            cur = (ttx, tty)
            while prev[cur] is not None:
                path.append(cur)
                cur = prev[cur]
            path.reverse()
            return path
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in prev and grid[ny][nx] in WALK:
                prev[(nx, ny)] = (x, y)
                dq.append((nx, ny))
    return None

moves = 0
stuck = 0
last = None
result = {'arrived': False, 'moves': 0, 'final_pos': None}
for _ in range(max_iter):
    st = tools['get_game_state']()
    md = tools['get_map_data']() or {}
    grid = md.get('grid') or []
    if not grid:
        result = {'error': 'no grid', 'final_pos': None}
        break
    p = md.get('player') or {}
    px, py = p.get('x', 0), p.get('y', 0)
    h = len(grid)
    w = len(grid[0]) if h else 0
    if (px, py) == (tx, ty):
        result = {'arrived': True, 'moves': moves, 'final_pos': (px, py)}
        break
    ctx = get_ctx(st)
    if ctx in ('battle', 'dialogue'):
        tools['press_buttons'](buttons=['A', 'A', 'A', 'A', 'A'], reasoning='move_to2: clearing battle/dialogue text')
        continue
    if last == (px, py):
        stuck += 1
        if stuck >= 3:
            result = {'error': 'stuck', 'moves': moves, 'final_pos': (px, py), 'stopped_at': (px, py)}
            break
    else:
        stuck = 0
    last = (px, py)
    path = bfs(grid, px, py, tx, ty)
    if not path:
        result = {'error': 'no path', 'moves': moves, 'final_pos': (px, py)}
        break
    nx, ny = path[0]
    if ny < py:
        btn = 'UP'
    elif ny > py:
        btn = 'DOWN'
    elif nx < px:
        btn = 'LEFT'
    else:
        btn = 'RIGHT'
    tools['press_buttons'](buttons=[btn], reasoning=f'move_to2 step {moves}: ({px},{py})->({nx},{ny}) toward ({tx},{ty})')
    moves += 1
    result = {'arrived': False, 'moves': moves, 'final_pos': (px, py)}
