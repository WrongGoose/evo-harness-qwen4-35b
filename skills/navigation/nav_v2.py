"""nav_v2 (hardened BFS nav)

Battle/dialogue-aware BFS navigation. Args: x, y, max_presses (default 80). Ledge tiles ↓/←/→ walkable with correct one-way direction. Returns status arrived|unreachable(with pos/target)|battle_stall|max_presses. Use for all 3+ tile movement.

effectiveness: high
"""
import collections
tx, ty = args.get('x'), args.get('y')
max_presses = args.get('max_presses', 80)
WALK = set('.~DI?O*')
presses = 0
battle_ct = 0
arrived = False
result = {}
DIRMAP = {(0,1):'DOWN',(0,-1):'UP',(1,0):'RIGHT',(-1,0):'LEFT'}
while presses < max_presses:
    try:
        st = tools['get_game_state']()
        txt = st.get('state_text', '') or ''
    except Exception:
        txt = ''
    try:
        data = tools['get_map_data']()
    except Exception:
        data = None
    if not isinstance(data, dict) or not data.get('grid'):
        presses += 1
        tools['press_buttons'](buttons=['A'], reasoning='nav_v2: no grid; drain')
        continue
    grid = data['grid']
    pos = data.get('player') or {}
    px, py = int(pos.get('x', 0)), int(pos.get('y', 0))
    if 'Game State: battle' in txt:
        battle_ct += 1
        if battle_ct > 10:
            result = {'status': 'battle_stall', 'presses': presses}
            break
        tools['press_buttons'](buttons=['A', 'A'], reasoning='nav_v2: battle; FIGHT>SCRATCH')
        presses += 2
        continue
    if 'Game State: overworld' not in txt:
        presses += 1
        tools['press_buttons'](buttons=['A'], reasoning='nav_v2: drain dialogue/menu')
        continue
    if (px, py) == (tx, ty):
        arrived = True
        break
    def ch(x, y):
        if 0 <= y < len(grid):
            row = grid[y]
            return row[x] if 0 <= x < len(row) else '#'
        return '#'
    prev = {(px, py): None}
    q = collections.deque([(px, py)])
    found = False
    while q:
        x, y = q.popleft()
        if (x, y) == (tx, ty):
            found = True
            break
        for dx, dy in ((0,1),(0,-1),(1,0),(-1,0)):
            nx, ny = x+dx, y+dy
            if (nx, ny) in prev:
                continue
            c = ch(nx, ny)
            ok = c in WALK or (c == '\u2193' and dy == 1) or (c == '\u2190' and dx == -1) or (c == '\u2192' and dx == 1)
            if ok:
                prev[(nx, ny)] = (x, y)
                q.append((nx, ny))
    if not found:
        result = {'status': 'unreachable', 'pos': [px, py], 'target': [tx, ty], 'presses': presses}
        break
    chain = []
    node = (tx, ty)
    while prev[node] is not None:
        chain.append(node)
        node = prev[node]
    chain.reverse()
    btns = []
    for node in chain[:6]:
        par = prev[node]
        btns.append(DIRMAP[(node[0]-par[0], node[1]-par[1])])
    tools['press_buttons'](buttons=btns, reasoning='nav_v2: batch toward (%s,%s)' % (tx, ty))
    presses += len(btns)
if not result:
    result = {'status': 'arrived' if arrived else 'max_presses', 'pos': [px, py], 'target': [tx, ty], 'presses': presses}
result = result
