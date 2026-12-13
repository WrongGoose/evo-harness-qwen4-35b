"""BFS Run (recompute-per-press)

Navigates from current position to (x,y) on the current map. Recomputes BFS from the authoritative get_map_data grid every iteration (NPC-aware), presses one button, verifies movement; exits cleanly reporting interruption (battle/dialog), enclosure, or stall. Use for any walk of 3+ tiles on a known map.

effectiveness: medium
"""
from collections import deque
BTN={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
WALK=set('.~DI')
tx,ty=args['x'],args['y']
max_press=args.get('max_press',150)
pressed=0
result={'ok':False}
stall={}
px,py=0,0
try:
    for _ in range(max_press):
        st=tools['get_map_data']()
        gs=tools['get_game_state']()
        txt=gs.get('state_text','')
        if 'overworld' not in txt:
            result={'ok':False,'error':'interrupted_not_overworld','tail':txt[-300:],'pressed':pressed}
            break
        px,py=st['player']['x'],st['player']['y']
        if (px,py)==(tx,ty):
            result={'ok':True,'arrived':True,'pressed':pressed}
            break
        g=st['grid']; H=len(g); W=max(len(r) for r in g)
        def tile(x,y):
            if 0<=y<H:
                r=g[y]
                return r[x] if x<len(r) else '#'
            return '#'
        NPC=set((o['x'],o['y']) for o in st.get('objects',[]))
        prev={(px,py):None}
        q=deque([(px,py)])
        found=None
        while q:
            x,y=q.popleft()
            if (x,y)==(tx,ty):
                found=(x,y); break
            for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)):
                nx,ny=x+dx,y+dy
                if (nx,ny) in prev or not(0<=nx<W and 0<=ny<H) or (nx,ny) in NPC: continue
                if tile(nx,ny) in WALK:
                    prev[(nx,ny)]=(x,y)
                    q.append((nx,ny))
        if found is None:
            result={'ok':False,'error':'no_path_enclosure','pos':[px,py]}
            break
        path=[]
        cur=found
        while prev[cur] is not None:
            path.append(cur); cur=prev[cur]
        path.reverse()
        btn=BTN[(path[0][0]-px,path[0][1]-py)]
        key=(px,py,btn)
        stall[key]=stall.get(key,0)+1
        if stall[key]>=3:
            result={'ok':False,'error':'stalled','pos':[px,py],'btn':btn}
            break
        tools['press_buttons'](buttons=[btn],reasoning='BFS run: %s toward (%d,%d) from (%d,%d)'%(btn,tx,ty,px,py))
        pressed+=1
        st2=tools['get_map_data']()
        if (st2['player']['x'],st2['player']['y'])==(px,py):
            continue
    else:
        result={'ok':False,'error':'max_press','pos':[px,py]}
except Exception as e:
    result={'ok':False,'error':repr(e)}
