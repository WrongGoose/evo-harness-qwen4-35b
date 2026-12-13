"""bfs_walk

BFS pathfinding walker: run_skill with args {x, y, max_moves}. Replans every step from live map data, treats N/W/# as blocked, returns status='arrived' or 'interrupted' if a battle/dialogue takes over.

effectiveness: high
"""
tx, ty = args.get('x', 0), args.get('y', 0)
max_moves = args.get('max_moves', 150)
moves = 0
stuck = 0
last = None
dirs = [(0,1),(1,0),(0,-1),(-1,0)]
names = {(0,1):'DOWN',(1,0):'RIGHT',(0,-1):'UP',(-1,0):'LEFT'}
from collections import deque
status = 'gave_up'
for i in range(max_moves):
    st = tools['get_game_state']()
    gs = st.get('raw_state', {}).get('game', {}).get('mode', '') if isinstance(st.get('raw_state'), dict) else ''
    state_text = st.get('state_text', '')
    if 'Game State: overworld' not in state_text and 'overworld' not in state_text:
        status = 'interrupted'
        break
    md = tools['get_map_data']()
    grid = md['grid']; px, py = md['player']['x'], md['player']['y']
    W, H = md['dimensions']['width'], md['dimensions']['height']
    if (px, py) == (tx, ty):
        status = 'arrived'; break
    walk = set('.~DIO?!')
    prev = {(px, py): None}
    q = deque([(px, py)])
    found = None
    while q:
        x, y = q.popleft()
        if (x, y) == (tx, ty):
            found = (x, y); break
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in prev:
                if grid[ny][nx] in walk:
                    prev[(nx, ny)] = (x, y)
                    q.append((nx, ny))
    if found is None:
        status = 'no_path'; break
    path = []
    n = found
    while prev[n] is not None:
        path.append(n); n = prev[n]
    path.reverse()
    nxt = path[0]
    btn = names[(nxt[0] - px, nxt[1] - py)]
    res = tools['press_buttons'](buttons=[btn], reasoning=f'bfs_walk step {i}: toward ({tx},{ty})')
    moves += 1
    st2 = tools['get_game_state']()
    md2 = tools['get_map_data']()
    np_ = (md2['player']['x'], md2['player']['y'])
    if last == np_:
        stuck += 1
        if stuck >= 5:
            status = 'stuck'; break
    else:
        stuck = 0
    last = np_
else:
    status = 'max_moves'
result = {'status': status, 'moves': moves, 'final': last}
