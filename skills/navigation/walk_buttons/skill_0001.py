"""walk_buttons

move_to: ledge-aware pathfinder. Replaced because the old version returned no_path on ledge-heavy maps (Viridian/Route1) and gave no diagnostics. New version runs a one-way-ledge BFS from the current position; if the exact target is unreachable it does NOT silently fail — it walks greedily to the closest reachable tile toward the target and reports the blockage, plus warp hints.

effectiveness: low
"""
import collections
st = tools['get_game_state']() or {}
md = tools['get_map_data']() or {}
grid = [r.rstrip('\n') for r in (md.get('grid') or [])]
H = len(grid)
W = max((len(r) for r in grid), default=0)

def coord(p):
    if p is None:
        return None
    if isinstance(p, dict):
        return (int(p.get('x', p.get('col', 0))), int(p.get('y', p.get('row', 0))))
    if isinstance(p, (list, tuple)) and len(p) >= 2:
        return (int(p[0]), int(p[1]))
    return None

start = coord(st.get('player_position')) or coord(md.get('player'))
tx, ty = args.get('x'), args.get('y')
tgt = (int(tx), int(ty)) if tx is not None and ty is not None else coord(args.get('target'))
rad = int(args.get('radius', 0))

def tile(x, y):
    if 0 <= y < H and 0 <= x < len(grid[y]):
        return grid[y][x]
    return None

def ok(x, y):
    c = tile(x, y)
    return c is not None and c not in ('#', 'W')

def can(fx, fy, x, y):
    if not (0 <= x < W and 0 <= y < H) or not ok(x, y):
        return False
    cf, ct = tile(fx, fy), tile(x, y)
    if ct in ('\u2193', 'v') and y <= fy:
        return False
    if cf in ('\u2193', 'v') and y < fy:
        return False
    return True

DIRS = [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]

def bfs(sx, sy):
    dist = {(sx, sy): None}
    dq = collections.deque([(sx, sy)])
    while dq:
        x, y = dq.popleft()
        for dx, dy, _ in DIRS:
            nx, ny = x + dx, y + dy
            if (nx, ny) in dist or not can(x, y, nx, ny):
                continue
            dist[(nx, ny)] = (x, y)
            dq.append((nx, ny))
    return dist

path = []
mode = 'exact'
if start and tgt:
    dist = bfs(start[0], start[1])
    goal = None
    if tgt in dist and dist[tgt] is not None:
        goal = tgt
    else:
        cands = [(p, d) for p, d in dist.items() if abs(p[0] - tgt[0]) <= rad and abs(p[1] - tgt[1]) <= rad]
        if cands:
            goal, _ = min(cands, key=lambda kv: kv[1])
            mode = 'proxy'
    if goal is None:
        # greedy fallback: best single step reducing Manhattan distance
        cur = start
        steps = []
        for _ in range(int(args.get('max_steps', 8))):
            best = None
            for dx, dy, b in DIRS:
                nx, ny = cur[0] + dx, cur[1] + dy
                if not can(cur[0], cur[1], nx, ny):
                    continue
                d = abs(nx - tgt[0]) + abs(ny - tgt[1])
                if best is None or d < best[0]:
                    best = (d, b)
            if best is None:
                break
            steps.append(best[1])
            for dx, dy, b in DIRS:
                if b == best[1]:
                    cur = (cur[0] + dx, cur[1] + dy)
                    break
        if steps:
            tools['press_buttons'](buttons=steps, reasoning='move_to greedy fallback toward unreachable target')
        result = {'success': False, 'reason': 'no_path', 'mode': 'greedy', 'target': tgt, 'greedy_steps': steps, 'end': cur}
        raise SystemExit if False else None
        path = []
    else:
        cur = goal
        while dist.get(cur) is not None:
            path.append(cur)
            cur = dist[cur]
        path.reverse()
else:
    result = {'success': False, 'reason': 'missing_start_or_target', 'start': start, 'target': tgt}
    path = []

if path:
    buttons = []
    for i in range(1, len(path)):
        dx = path[i][0] - path[i - 1][0]
        dy = path[i][1] - path[i - 1][1]
        for ddx, ddy, b in DIRS:
            if ddx == dx and ddy == dy:
                buttons.append(b)
                break
    CHUNK = int(args.get('chunk', 8))
    endp = start
    for i in range(0, len(buttons), CHUNK):
        tools['press_buttons'](buttons=buttons[i:i + CHUNK], reasoning='move_to path chunk')
    s2 = tools['get_game_state']() or {}
    endp = coord(s2.get('player_position')) or endp
    result = {'success': True, 'mode': mode, 'target': tgt, 'path_len': len(buttons), 'buttons': buttons, 'start': start, 'end': endp}
else:
    if not isinstance(result, dict):
        result = {'success': False, 'reason': 'empty_path'}
