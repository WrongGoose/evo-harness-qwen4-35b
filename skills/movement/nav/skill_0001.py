"""BFS Nav (code)

BFS pathfinding navigation using grid from get_map_data. Args: {x, y, mode:'avoid_grass'|'allow_grass', use_ledges:bool, max_iterations:int}. Re-reads position each iteration, presses asserted 12-tile batches, reports enclosure instead of spinning. Returns {arrived, pos, target, presses, batches, component_reachable}.

effectiveness: high
"""
from collections import deque
WALK = set('.~DI'); LEDGE = '↓←→'
BTN = {(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
st = tools['get_map_data'](); g = st['grid']
H = len(g); W = len(g[0]) if H else 0
def tile(x,y):
    if 0<=x<W and 0<=y<H:
        r=g[y]; return r[x] if x<len(r) else '#'
    return '#'
tx,ty = args['x'], args['y']
mode = args.get('mode','avoid_grass')
use_ledges = args.get('use_ledges', False)
WALKM = WALK if mode=='allow_grass' else set('.DI')
npcs = {(o['x'],o['y']) for o in st.get('objects',[])}
def passable(x,y,walkm):
    if not(0<=x<W and 0<=y<H): return False
    if (x,y) in npcs: return False
    return tile(x,y) in walkm
def bfs():
    s=(st['player']['x'], st['player']['y']); prev={s:None}; q=deque([s]); found=None
    while q:
        x,y=q.popleft()
        if (x,y)==(tx,ty): found=(x,y); break
        for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)):
            nx,ny=x+dx,y+dy
            if (nx,ny) in prev: continue
            ch=tile(nx,ny)
            if passable(nx,ny,WALKM):
                prev[(nx,ny)]=(x,y); q.append((nx,ny))
            elif use_ledges and ch in LEDGE:
                ly=ny
                while ly<H and tile(nx,ly) in (WALK|set(LEDGE)) and (nx,ly) not in npcs:
                    ly+=1
                if ly<H and tile(nx,ly) in WALK and (nx,ly) not in npcs:
                    prev[(nx,ly)]=((x,y),BTN[(dx,dy)]); q.append((nx,ly))
    if found is None: return None
    out=[]; cur=found
    while prev[cur] is not None:
        par,b = prev[cur]; out.append(b); cur=par
    return out[::-1]
last,stuck,arrived,presses,batches = None,0,False,0,0
path=None
for it in range(args.get('max_iterations',10)):
    st = tools['get_map_data'](); p=st['player']; pos=(p['x'],p['y'])
    if pos==(tx,ty): arrived=True; break
    if pos==last:
        stuck+=1
        if stuck>=3: break
    else: stuck,last=0,pos
    path=bfs()
    if path is None: break
    batch=path[:12]
    tools['press_buttons'](buttons=batch, reasoning='nav_bfs i%d %s ->(%d,%d)'%(it,''.join(batch),tx,ty))
    batches+=1; presses+=len(batch)
result={'arrived':arrived,'pos':pos,'target':(tx,ty),'batches':batches,'presses':presses,'component_reachable':path is not None}
