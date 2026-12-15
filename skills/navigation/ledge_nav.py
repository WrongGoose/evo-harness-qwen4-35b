"""ledge_nav (ledge-jump aware BFS to east edge)

Navigate to a target x-coordinate on maps with ↓/←/→ ledges. Computes a ledge-physics-aware BFS path (ledges passable only in arrow direction, jump slides across consecutive ledge tiles; UP onto ↓ blocked per mem_0018/mem_0097), merges objects into blocked set, presses one button per iteration, recomputes on stuck, returns immediately if context becomes battle. Args: min_x (default 87), max_presses (default 40).

effectiveness: high
"""
import json
from collections import deque

min_x = args.get('min_x', 87)
max_presses = args.get('max_presses', 40)

def compute():
    data = tools['get_map_data']()
    grid = data['grid']
    H = len(grid); W = len(grid[0])
    px, py = data['player']['x'], data['player']['y']
    objs = {(o['x'], o['y']) for o in data.get('objects', [])}
    ledge_dir = {'\u2193':'DOWN','\u2190':'LEFT','\u2192':'RIGHT','\u2191':'UP'}
    blocked = set('#NW')
    dxyz = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
    def terrain(x,y):
        if not (0<=x<W and 0<=y<H): return '#'
        return grid[y][x]
    def do_move(x,y,d):
        dx,dy = dxyz[d]
        nx,ny = x+dx,y+dy
        c = terrain(nx,ny)
        if c in ledge_dir:
            if ledge_dir[c]!=d: return None
            cx,cy = nx,ny
            while True:
                ax,ay = cx+dx,cy+dy
                ac = terrain(ax,ay)
                if ac in ledge_dir and ledge_dir[ac]==d and (ax,ay) not in objs:
                    cx,cy = ax,ay
                else:
                    break
            return (cx+dx, cy+dy)
        if c in blocked or (nx,ny) in objs: return None
        return (nx,ny)
    start=(px,py)
    seen={start:None}; q=deque([start]); goal=None
    while q:
        x,y=q.popleft()
        if x>=min_x:
            goal=(x,y); break
        for d in ['UP','DOWN','LEFT','RIGHT']:
            nxt=do_move(x,y,d)
            if nxt and nxt not in seen:
                seen[nxt]=((x,y),d); q.append(nxt)
    if goal is None: return None, None
    path=[]; cur=goal
    while seen[cur] is not None:
        prev,d=seen[cur]; path.append(d); cur=prev
    path.reverse()
    return goal, path

result = {'status':'unknown'}
pressed = 0
last = None
stuck = 0
path = None
for i in range(max_presses):
    st = tools['get_game_state']()
    txt = st.get('state_text','') if isinstance(st, dict) else str(st)
    if 'Game State: battle' in txt:
        result = {'status':'interrupted_battle','pressed':pressed,'last_pos':last}
        break
    data = tools['get_map_data']()
    pos = (data['player']['x'], data['player']['y'])
    if pos[0] >= min_x:
        result = {'status':'arrived_east','pos':pos,'pressed':pressed}
        break
    if path is None or pressed >= len(path):
        goal, path = compute()
        if goal is None:
            result = {'status':'unreachable','pos':pos}
            break
        pressed = 0
    d = path[pressed]
    tools['press_buttons'](buttons=[d], reasoning=f'ledge_nav iter {pressed}: {d} toward east edge x>={min_x}')
    pressed += 1
    data2 = tools['get_map_data']()
    npos = (data2['player']['x'], data2['player']['y'])
    if npos == last:
        stuck += 1
        if stuck >= 2:
            path = None; stuck = 0
            if pressed >= max_presses:
                result = {'status':'stuck','pos':npos,'pressed':pressed}
                break
            continue
    else:
        stuck = 0
    last = npos
    if npos[0] >= min_x:
        result = {'status':'arrived_east','pos':npos,'pressed':pressed}
        break
else:
    result = {'status':'max_presses','pressed':pressed,'pos':last}
