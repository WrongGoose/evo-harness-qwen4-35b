"""nav_v2 (object-aware hardened BFS)

BFS nav that merges data['objects'] sprites into the blocked set, caps presses at path_length+6, and returns immediately on interruption. Use on ALL maps, especially interiors with NPCs.

effectiveness: high
"""
tx, ty = args.get('x'), args.get('y')
data = tools['get_map_data']()
grid = [list(r) for r in data['grid']]
for o in data.get('objects', []):
    if 0 <= o['y'] < len(grid) and 0 <= o['x'] < len(grid[0]):
        grid[o['y']][o['x']] = '#'
blocked = set('#NWtG')
px, py = data['player']['x'], data['player']['y']
from collections import deque
q = deque([(px, py)])
prev = {(px, py): None}
found = (px, py) == (tx, ty)
while q and not found:
    x, y = q.popleft()
    for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid) and (nx, ny) not in prev and grid[ny][nx] not in blocked:
            prev[(nx, ny)] = (x, y, dx, dy)
            q.append((nx, ny))
            if (nx, ny) == (tx, ty):
                found = True
                break
if not found:
    result = {'status': 'unreachable', 'pos': (px, py), 'target': (tx, ty)}
else:
    path = []
    cur = (tx, ty)
    while prev[cur]:
        x, y, dx, dy = prev[cur]
        path.append((dx, dy))
        cur = (x, y)
    path.reverse()
    cap = len(path) + 6
    btnmap = {(0, 1): 'DOWN', (0, -1): 'UP', (1, 0): 'RIGHT', (-1, 0): 'LEFT'}
    presses = 0
    cx, cy = px, py
    status = 'arrived'
    for dx, dy in path:
        tools['press_buttons'](buttons=[btnmap[(dx, dy)]], reasoning=f'BFS nav toward ({tx},{ty}) step {presses+1}/{len(path)}')
        presses += 1
        st = tools['get_game_state']()
        p = st.get('player_position', {})
        if p.get('x') != cx + dx or p.get('y') != cy + dy:
            status = 'interrupted'
            break
        cx, cy = cx + dx, cy + dy
        if presses > cap:
            status = 'max_presses'
            break
    result = {'status': status, 'pos': (cx, cy), 'target': (tx, ty), 'presses': presses}
