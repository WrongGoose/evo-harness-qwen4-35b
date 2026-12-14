"""BFS Nav (code)

BFS Nav (code). Must never read map dimensions as a container: get_map_data()['dimensions']['width'] is an int, and len() on it raised 'object of type 'int' has no len()' at steps 4052/4065/4081. Use len(grid) for height and max(len(row) for row in grid) for width. Prefer delegating to the new map_probe_bfs skill for dumps and routing.

effectiveness: medium
"""
import collections
md = tools['get_map_data']()
st = tools['get_game_state']()
grid = list(md.get('grid') or [])
if not grid:
    result = {'success': False, 'error': 'empty grid'}
else:
    W = max(len(r) for r in grid)
    grid = [r.ljust(W, '#') for r in grid]
    p = md.get('player') or st.get('player_position') or [0, 0]
    px, py = int(p[0]), int(p[1])
    goals = [tuple(g) for g in (args.get('goals') or [[args.get('x'), args.get('y')]]) if g and g[0] is not None]
    BASE = set('.~DI?Oo ')
    DIRS = {'UP': (0, -1), 'DOWN': (0, 1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}
    def moves(x, y):
        out = []
        for n, (dx, dy) in DIRS.items():
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < len(grid) and grid[ny][nx] in BASE:
                out.append(n)
        return out
    start = (px, py)
    prev = {start: (None, None)}
    q = collections.deque([start])
    found = None
    gset = set(goals)
    while q:
        x, y = q.popleft()
        if (x, y) in gset:
            found = (x, y)
            break
        for m in moves(x, y):
            dx, dy = DIRS[m]
            n = (x + dx, y + dy)
            if n not in prev:
                prev[n] = ((x, y), m)
                q.append(n)
    if found is None:
        result = {'success': False, 'error': 'unreachable', 'from': [px, py], 'goals': goals}
    else:
        seq = []
        cur = found
        while cur != start:
            par, m = prev[cur]
            seq.append(m)
            cur = par
        seq.reverse()
        tools['press_buttons'](buttons=seq[:int(args.get('chunk', 30))], reasoning='BFS chunk toward %s' % goals)
        s = tools['get_game_state']()
        result = {'success': True, 'path_len': len(seq), 'state': str(s.get('context')), 'position': s.get('player_position'), 'note': 'no ledge/encounter handling - prefer navigation/ledge_bfs_pilot'}
