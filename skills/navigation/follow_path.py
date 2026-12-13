"""follow_path

Execute a precomputed BFS path. Args: {path: [[x,y],...]} starting at current position. Presses the button for each hop, verifies position each step, aborts on 4 consecutive stalls, detects map-change (warp) mid-path. Use for long routes with ledge gaps that naive move_to cannot handle.

effectiveness: high
"""
path = [tuple(p) for p in args.get('path', [])]
res = {'arrived': False, 'pos': None, 'location': None, 'abort': None, 'presses': 0}
if not path:
    res['abort'] = 'no_path'
else:
    i = 1
    stall = 0
    presses = 0
    md = tools['get_map_data']()
    cur = (md['player']['x'], md['player']['y'])
    if cur != path[0] and cur in path:
        i = path.index(cur)
    loc = str(tools['get_game_state']().get('location', ''))
    while i < len(path) and presses < 130:
        loc = str(tools['get_game_state']().get('location', ''))
        if 'Route1' not in loc:
            res['arrived'] = True
            break
        md = tools['get_map_data']()
        px, py = md['player']['x'], md['player']['y']
        nx, ny = path[i]
        if (px, py) == (nx, ny):
            i += 1
            continue
        if nx == px:
            btn = 'UP' if ny < py else 'DOWN'
        elif ny == py:
            btn = 'LEFT' if nx < px else 'RIGHT'
        elif abs(nx - px) >= abs(ny - py):
            btn = 'RIGHT' if nx > px else 'LEFT'
        else:
            btn = 'DOWN' if ny > py else 'UP'
        tools['press_buttons'](buttons=[btn], reasoning=f'follow_path step {i}: ({px},{py})->({nx},{ny})')
        presses += 1
        loc2 = str(tools['get_game_state']().get('location', ''))
        if 'Route1' not in loc2:
            res['arrived'] = True
            break
        md2 = tools['get_map_data']()
        if (md2['player']['x'], md2['player']['y']) == (px, py):
            stall += 1
            if stall >= 4:
                res['abort'] = f'stuck at ({px},{py}) targeting ({nx},{ny}) index {i}'
                break
        else:
            stall = 0
            i += 1
    md3 = tools['get_map_data']()
    res['pos'] = (md3['player']['x'], md3['player']['y'])
    res['location'] = str(tools['get_game_state']().get('location', ''))
    res['presses'] = presses
    if not res['arrived'] and not res['abort']:
        res['arrived'] = res['pos'] == tuple(path[-1]) or len(res['location']) > 0 and res['location'] != 'Route1'
result = res
