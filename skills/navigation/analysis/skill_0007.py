"""map_probe_bfs

Robust map introspection + BFS probe. Dumps the current map grid with row indices, player position, location name and full warp list WITHOUT crashing on the int-valued 'dimensions' field (the bug that broke steps 4052/4065/4081). If args['tx']/args['ty'] are supplied it BFS-paths from the player to the target over non-'#'/'W' tiles and returns the press sequence; with args['execute']=true it presses the path (append args['extra'] presses to cover two-press edge/door warps). Use this instead of hand-written run_code whenever the agent needs to read a map or plan a route.

effectiveness: high
"""
