"""nav_bfs_exec (executable BFS nav with interruption handling)

EXECUTABLE BFS navigation to exact (x,y). Recomputes path from live grid every press (recompute-per-press), treats NPC tiles as blocked, absorbs dialogue/battle interruptions by pressing A until overworld, then resumes BFS. Args: x, y, max_moves (default 50). Run: run_skill(skill_id='nav_bfs_exec', args={'x':4,'y':18,'max_moves':50}). Returns arrived/reason. Nav targets must be tiles read off the grid; walkable = . ~ D I.

effectiveness: high
"""
from collections import deque
tx = int(args.get('x')); ty = int(args.get('y'))
max_moves = int(args.get('max_moves', 50))
WALK = set('.~DI')
arrived = False
reason = 'max_moves'
mv = 0
for mv in range(max_moves):
    st = tools['get_game_state']()
    txt = st.get('state_text', '') or ''
    if ('AVAILABLE ACTIONS' in txt) or ('Game State: overworld' not in txt):
        tools['press_buttons'](buttons=['A'], reasoning='nav absorb dialogue/battle %d' % mv)
        continue
    md = tools['get_map_data']()
    px = md['player']['x']; py = md['player']['y']
    if (px, py) == (tx, ty):
        arrived = True; reason = 'arrived'
        break
    grid = md['grid']
    npc = set((o['x'], o['y']) for o in md.get('objects', []) if 'BALL' not in str(o.get('sprite_name', '')))
    H = len(grid); W = len(grid[0])
    def passable(x, y):
        if not (0 <= x < W and 0 <= y < H):
            return False
        if (x, y) in npc:
            return False
        return grid[y][x] in WALK
    start = (px, py)
    prev = {start: None}
    dq = deque([start])
    goal = None
    while dq:
        cur = dq.popleft()
        if cur == (tx, ty):
            goal = cur
            break
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            nx = cur[0] + dx; ny = cur[1] + dy
            if passable(nx, ny) and (nx, ny) not in prev:
                prev[(nx, ny)] = cur
                dq.append((nx, ny))
    if goal is None:
        reason = 'unreachable'
        break
    cur = goal
    path = []
    while prev[cur] is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    nx = path[0][0]; ny = path[0][1]
    if ny < py: btn = 'UP'
    elif ny > py: btn = 'DOWN'
    elif nx < px: btn = 'LEFT'
    else: btn = 'RIGHT'
    tools['press_buttons'](buttons=[btn], reasoning='nav_bfs_exec step %d: (%d,%d)->(%d,%d)' % (mv, px, py, nx, ny))
result = {'arrived': arrived, 'reason': reason, 'moves': mv + 1}
