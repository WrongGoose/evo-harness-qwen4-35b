# chunked_bfs_route_runner

Looping subagent that owns an entire long overworld trek end-to-end: computes a ledge/NPC-aware BFS with run_code, executes it in bounded press chunks, absorbs or drains wild/trainer interruptions, then RE-DERIVES a fresh BFS from the true post-interruption coordinates until the goal warp fires. Directly replaces the agent's manual BFS->batch->desync->re-splice loop that consumed ~25 steps in this window.

- kind: looping, at most 50 turns
- tools: run_code, press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Execute the given route in <=8-tile chunks, surviving mid-route encounters by pausing, resolving battle, and recomputing from the true current position; never replay a stale path.

## Returns when

Return when (a) location changes to the destination map (warp fired), (b) turn budget is at 80% (partial report), (c) HP drops below 50% (heal flag), or (d) 4 consecutive iterations with no coordinate change (stall flag).

## Instructions

Run a route in short chunks of at most ~8 tiles of path, re-reading game state after every chunk. CRITICAL: if Context becomes 'battle' at any point, stop navigation immediately — the map grid is hidden during battle and any further nav call will return error "'grid'". Hand the encounter off (or drive it to closure) and only resume after Context returns to 'overworld'. After a battle closes, ALWAYS recompute the remaining path from the current reported coordinates; never replay the pre-interruption press list, because the player may have been displaced or the encounter may have consumed part of the route. If a chunk returns arrived:false with batches:0 / presses:0, the target is outside the player's reachable component: do not retry the same target, instead report the farthest reachable tile toward the target and flag it. If a nav call returns error "'grid'" while already in overworld, refresh map data once and retry once before falling back to manual presses. Never plan a chunk that steps on a warp_events tile (stair/door 'D' or a map edge) unless the directive explicitly requires that warp; if one fires anyway, record the landing map and coords in your final summary.
