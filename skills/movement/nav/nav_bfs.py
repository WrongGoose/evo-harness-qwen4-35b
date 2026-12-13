"""BFS Nav

Walkable-tile BFS to (x,y), re-plans every batch, press 10-tile batches until arrived. Use for ALL moves of 3+ tiles.

effectiveness: unverified
"""
from collections import deque
WALK = set('.~DI')
BTN = {(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
tx, ty = args['x'], args['y']
def bfs(st):
    g = st['grid']; H = len(g); W = len(g[0]) if H else 0
    p = st['player']; s = (p['x'], p['y'])
    if s == (tx, ty): return []
    prev = {s: None}; q = deque([s])
    while q:
        x, y = q.popleft()
        for dx, dy in ((0,-1),(0,1),(-1,0),(1,0)):
            nx, ny = x+dx, y+dy
            if (nx,ny) in prev or not (0<=nx<W and 0<=ny<H): continue
            ch = g[ny][nx] if nx < len(g[ny]) else '#'
            if (nx,ny) == (tx,ty) or ch in WALK:
                prev[(nx,ny)] = (x,y); q.append((nx,ny))
    x, y = tx, ty
    if (x,y) not in prev: return None
    out = []
    while prev[(x,y)] is not None:
        px, py = prev[(x,y)]; out.append(BTN[(x-px, y-py)]); x, y = px, py
    return out[::-1]
last, stuck, batches, presses, arrived = None, 0, 0, 0, False
for it in range(args.get('max_iterations', 40)):
    st = tools['get_map_data'](); p = st['player']; pos = (p['x'], p['y'])
    if pos == (tx, ty): arrived = True; break
    if pos == last:
        stuck += 1
        if stuck >= 3: break
    else: stuck, last = 0, pos
    path = bfs(st)
    if path is None: break
    batch = path[:10]
    tools['press_buttons'](buttons=batch, reasoning='nav_bfs i%d: %s toward (%d,%d)' % (it, ''.join(batch), tx, ty))
    batches += 1; presses += len(batch)
result = {'arrived': arrived, 'pos': pos, 'target': (tx,ty), 'batches': batches, 'presses': presses}
