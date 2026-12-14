"""forest_trek (recompute-per-press, ?/O walkable)

Walk one machine-BFS step per iteration to a target tile in the current map. CORRECTED walkability: base_walk='.~DI?O' so '?' hidden items and 'O' balls do NOT sever the flood fill (the bug that faked component 35 at step 3839). Handles wild battles/dialogue stalls by pressing A when position+map+context are unchanged. Args: {target:[x,y], loc:'LocationName', max_iter:int}. Use for any long trek; exits when standing on target.

effectiveness: high
"""
import collections
tx, ty = args['target']
want_loc = args.get('loc')
max_iter = args.get('max_iter', 260)
base_walk = set('.~DI?O')
DIRB = {(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
last_sig = None
fail = 0
A_stall_total = 0
arrived = False
result = {}
for it in range(max_iter):
    md = tools['get_map_data']()
    px, py = md['player']['x'], md['player']['y']
    loc = md['location']
    st = tools['get_game_state']()
    ctx = st.get('context', st.get('game_state', ''))
    if (px, py) == (tx, ty) and (want_loc is None or loc == want_loc):
        arrived = True
        break
    sig = (px, py, loc, str(ctx))
    if sig == last_sig:
        fail += 1
        if fail >= 2:
            A_stall_total += 1
            if A_stall_total > 20:
                result = {'arrived': False, 'reason': 'A-stall overflow', 'at': (px, py, loc), 'iter': it}
                break
            tools['press_buttons'](buttons=['A'], reasoning=f'iter {it}: no progress at {(px,py)} {loc}, draining context')
            last_sig = None
            fail = 0
            continue
    else:
        fail = 0
    last_sig = sig
    grid = md['grid']; W = md['dimensions']['width']; H = md['dimensions']['height']
    def wlok(x, y):
        return 0 <= x < W and 0 <= y < H and grid[y][x] in base_walk
    start = (px, py)
    prev = {start: None}
    q = collections.deque([start]); seen = {start}
    while q:
        x, y = q.popleft()
        for d in ((0,-1),(0,1),(-1,0),(1,0)):
            nx, ny = x + d[0], y + d[1]
            if wlok(nx, ny) and (nx, ny) not in seen:
                seen.add((nx, ny)); prev[(nx, ny)] = (x, y); q.append((nx, ny))
    if (tx, ty) not in seen:
        tools['press_buttons'](buttons=['A'], reasoning=f'iter {it}: target ({tx},{ty}) unreachable from {(px,py)} {loc}, drain context')
        continue
    cur = (tx, ty); first = None
    while prev[cur] is not None:
        p = prev[cur]; first = (p, (cur[0]-p[0], cur[1]-p[1])); cur = p
    btn = DIRB[first[1]]
    tools['press_buttons'](buttons=[btn], reasoning=f'iter {it}: at {(px,py)} {loc}, step {btn} toward ({tx},{ty})')
result = {'arrived': arrived, 'final': (md['player']['x'], md['player']['y'], md['location']), 'iter': it}
