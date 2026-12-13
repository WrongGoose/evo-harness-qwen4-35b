"""move_to (defensive v3)

BFS pathfinding walker, replans every step from live map data. run_skill args {x, y, max_moves}. Returns status arrived/interrupted/no_path/stuck. Fixed version replacing the old KeyError 'grid' implementation.

effectiveness: high
"""
tx, ty = args.get('x', 0), args.get('y', 0)
max_moves = args.get('max_moves', 150)
from collections import deque
dirs = [(0,1),(1,0),(0,-1),(-1,0)]
names = {(0,1):'DOWN',(1,0):'RIGHT',(0,-1):'UP',(-1,0):'LEFT'}
moves = 0
stuck = 0
last = None
status = 'gave_up'
for i in range(max_moves):
    st = tools['get_game_state']()
    stext = st.get('state_text','')
    if 'overworld' not in stext.split('MOVEMENT PREVIEW')[0][:200] and 'Game State: overworld' not in stext:
        if 'Game State: overworld' not in stext:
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
    tools['press_buttons'](buttons=[btn], reasoning=f'move_to v3 step {i}: toward ({tx},{ty})')
    moves += 1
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
