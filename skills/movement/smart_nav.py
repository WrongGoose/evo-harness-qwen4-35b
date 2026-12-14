"""smart_nav (recompute-per-press nav with battle handling)

Navigates to a target tile one button-press at a time, recomputing BFS after EVERY press from the ACTUAL position (survives encounter/dialog absorption). Auto-handles non-overworld states (battle menu/move menu/text) by pressing A. At the target tile it presses UP repeatedly to walk off the north edge. Args: {'target': (x,y), 'max_iters': int}. Never raises; returns status dict.

effectiveness: high
"""
from collections import deque
target = tuple(args.get('target', (59, 0)))
max_iters = int(args.get('max_iters', 70))

def bfs_path(grid, start, goal, blocked_extra):
    def enterable(t, dx, dy):
        if t in '.~DI':
            return True
        if t == '\u2193':
            return dy == 1
        return False
    prev = {start: None}
    q = deque([start])
    found = None
    while q:
        x, y = q.popleft()
        if (x, y) == goal:
            found = (x, y); break
        for dx, dy in [(0,-1),(0,1),(-1,0),(1,0)]:
            nx, ny = x+dx, y+dy
            if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]):
                if (nx, ny) in blocked_extra:
                    continue
                t = grid[ny][nx]
                if enterable(t, dx, dy) and (nx, ny) not in prev:
                    prev[(nx, ny)] = (x, y)
                    q.append((nx, ny))
    if found is None:
        return None
    path = []
    node = found
    while prev[node] is not None:
        path.append(node); node = prev[node]
    path.reverse()
    return path

result = {'ok': False, 'iters': 0}
try:
    blocked_extra = set()
    last_pos = None
    stuck = 0
    edge_tries = 0
    for i in range(max_iters):
        result['iters'] = i + 1
        md = tools['get_map_data']()
        st = tools['get_game_state']()
        txt = st.get('state_text') or ''
        low = txt.lower()
        loc = str(md.get('location', '')).lower().replace(' ', '')
        if 'route3' not in loc:
            result = {'ok': True, 'phase': 'left_route3', 'location': md.get('location'), 'pos': [md['player']['x'], md['player']['y']], 'iters': i + 1}
            break
        if 'game state: overworld' not in low:
            tools['press_buttons'](buttons=['A'], reasoning='smart_nav: advance battle/dialog/menu text')
            continue
        px, py = md['player']['x'], md['player']['y']
        pos = (px, py)
        grid = md['grid']
        if pos == tuple(target):
            tools['press_buttons'](buttons=['UP'], reasoning='smart_nav: step off north edge at target')
            edge_tries += 1
            if edge_tries >= 4:
                result = {'ok': False, 'reason': 'edge walk-off failed', 'pos': [px, py], 'iters': i + 1}
                break
            continue
        path = bfs_path(grid, pos, tuple(target), blocked_extra)
        if path is None:
            result = {'ok': False, 'reason': 'no path (enclosure)', 'pos': [px, py], 'iters': i + 1}
            break
        nx, ny = path[0]
        dx, dy = nx - px, ny - py
        btn = 'UP' if dy < 0 else 'DOWN' if dy > 0 else 'RIGHT' if dx > 0 else 'LEFT'
        tools['press_buttons'](buttons=[btn], reasoning='smart_nav: step from (%d,%d) toward (%d,%d)' % (px, py, nx, ny))
        md2 = tools['get_map_data']()
        newpos = (md2['player']['x'], md2['player']['y'])
        if newpos == pos:
            stuck += 1
            if stuck >= 2:
                blocked_extra.add((nx, ny))
                stuck = 0
        else:
            stuck = 0
        last_pos = pos
    else:
        md = tools['get_map_data']()
        result = {'ok': False, 'reason': 'max_iters exhausted', 'pos': [md['player']['x'], md['player']['y']], 'location': md.get('location')}
except Exception as e:
    result = {'ok': False, 'error': str(e)}
