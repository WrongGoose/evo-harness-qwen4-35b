"""move_to

BFS pathfinding movement to (x,y) on current map. Avoids walls/NPCs/water. Stops early if location changes (warp) or stuck.

effectiveness: high
"""
target_x, target_y = args.get('x', 0), args.get('y', 0)
max_moves = args.get('max_moves', 40)
from collections import deque

start_loc = None
def bfs_path(grid, start, goal):
    walkable = set('.~DI')
    w = len(grid[0]); h = len(grid)
    q = deque([start]); prev = {start: None}
    while q:
        cur = q.popleft()
        if cur == goal:
            path = []
            while cur != start:
                p = prev[cur]
                path.append((cur[0]-p[0], cur[1]-p[1]))
                cur = p
            path.reverse()
            return path
        for dx, dy in ((0,-1),(0,1),(-1,0),(1,0)):
            nx, ny = cur[0]+dx, cur[1]+dy
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in prev:
                ch = grid[ny][nx] if nx < len(grid[ny]) else '#'
                if ch in walkable:
                    prev[(nx, ny)] = cur
                    q.append((nx, ny))
    return None

moves_done = 0
last_pos = None
stuck = 0
final = None
for step in range(max_moves):
    state = tools['get_game_state']()
    data = tools['get_map_data']()
    loc = data.get('location')
    if start_loc is None:
        start_loc = loc
    elif loc != start_loc:
        final = {'warped': True, 'location': loc, 'moves': moves_done}
        break
    pos = data['player']
    px, py = pos['x'], pos['y']
    if (px, py) == (target_x, target_y):
        final = {'arrived': True, 'moves': moves_done}
        break
    if last_pos == (px, py):
        stuck += 1
        if stuck >= 3:
            final = {'stuck': True, 'pos': (px, py), 'moves': moves_done}
            break
    else:
        stuck = 0
    last_pos = (px, py)
    grid = data['grid']
    path = bfs_path(grid, (px, py), (target_x, target_y))
    if not path:
        final = {'no_path': True, 'pos': (px, py)}
        break
    dx, dy = path[0]
    btn = 'UP' if dy == -1 else 'DOWN' if dy == 1 else 'LEFT' if dx == -1 else 'RIGHT'
    tools['press_buttons'](buttons=[btn], reasoning=f'BFS move step {moves_done}: {btn} toward ({target_x},{target_y})')
    moves_done += 1

if final is None:
    final = {'timeout': True, 'moves': moves_done}
result = final
