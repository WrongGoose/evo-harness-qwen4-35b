"""bfs_pilot (recompute-per-press navigation)

Recompute-per-press nav, but the agent never invoked it and instead re-derived paths by hand from raw grid rows (steps 6566-6599), including a bad path through wall tile (9,27). Prefer safe_batch_walk with grid pre-validation for corridor runs.

effectiveness: medium
"""
result = {'ok': False, 'iter': 0, 'pos': None, 'loc': None, 'err': None, 'battles': 0}
try:
    from collections import deque
    goal_y = args.get('goal_y', 0)
    WALK = set('.~DI')
    LE = '\u2193'
    pressed = 0
    edge_tries = 0
    guard = 0
    while pressed < 350 and guard < 900:
        guard += 1
        st = tools['get_game_state']()
        txt = (st.get('state_text') or '').lower()
        if 'overworld' not in txt:
            if 'fight' in txt and 'run' in txt:
                result['battles'] += 1
                for b in ('A', 'DOWN', 'DOWN', 'A'):
                    tools['press_buttons'](buttons=[b], reasoning='bfs_pilot: battle attack (Ember)')
                for _ in range(25):
                    st = tools['get_game_state']()
                    txt = (st.get('state_text') or '').lower()
                    if 'overworld' in txt or ('fight' in txt and 'run' in txt):
                        break
                    tools['press_buttons'](buttons=['A'], reasoning='bfs_pilot: dismiss battle text')
            else:
                tools['press_buttons'](buttons=['A'], reasoning='bfs_pilot: advance dialogue')
            continue
        pressed += 1
        result['iter'] = pressed
        data = tools['get_map_data']()
        grid = data['grid']
        H = data['dimensions']['height']
        W = data['dimensions']['width']
        px, py = data['player']['x'], data['player']['y']
        if py <= goal_y:
            if edge_tries >= 8:
                result['err'] = 'edge warp not firing from row 0'
                break
            edge_tries += 1
            tools['press_buttons'](buttons=['UP'], reasoning='bfs_pilot: walk off north edge at (%d,%d)' % (px, py))
            continue
        edge_tries = 0
        start = (px, py)
        par = {start: None}
        q = deque([start])
        goal = None
        while q:
            x, y = q.popleft()
            if y <= goal_y and (x, y) != start:
                goal = (x, y)
                break
            for dx, dy, bb in ((0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')):
                nx, ny = x + dx, y + dy
                if not (0 <= nx < W and 0 <= ny < H):
                    continue
                if (nx, ny) in par:
                    continue
                ch = grid[ny][nx]
                if dy == 1 and ch == LE:
                    fy = ny
                    while fy + 1 < H and grid[fy + 1][nx] == LE:
                        fy += 1
                    if fy + 1 < H and grid[fy + 1][nx] in WALK:
                        par[(nx, fy + 1)] = (x, y, bb)
                        q.append((nx, fy + 1))
                    continue
                if ch in WALK:
                    par[(nx, ny)] = (x, y, bb)
                    q.append((nx, ny))
        if goal is None:
            result['err'] = 'enclosure: no path to row %d from (%d,%d)' % (goal_y, px, py)
            break
        cur = goal
        btn = 'UP'
        while par[cur] is not None:
            fx, fy, b = par[cur]
            btn = b
            cur = (fx, fy)
        tools['press_buttons'](buttons=[btn], reasoning='bfs_pilot: press %d toward (%d,%d)' % (pressed, goal[0], goal[1]))
    st = tools['get_game_state']()
    result['pos'] = st.get('player_position')
    result['loc'] = st.get('location')
    result['ok'] = st.get('location') != 'Route3'
except Exception as e:
    result['err'] = repr(e)
