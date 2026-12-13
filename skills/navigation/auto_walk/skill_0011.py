"""grid_bfs_walk

Defensive BFS walker on the live grid (get_map_data with .get guards, falls back to parsing state_text ASCII). Ignores blocked chars ('#','N','!','*' plus any extra passed in args), computes a full button list, then presses it in small chunks with per-chunk position/context verification — stops on warp, battle, or repeated no-movement. This is the working replacement for the missing 'move_to2'/'bfs_walk' IDs and for hand-written run_code BFS.

effectiveness: high
"""
