# encounter_resilient_route_runner

Chunked navigation driver that survives wild-encounter interruptions instead of crashing on nav_bfs's 'grid' error, and recomputes the remaining path from the true post-battle position.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code, process_memory
- written by: evolved

## Directive

Navigate from the current position to the given (x,y) target in the current map, in small chunks, handling any wild encounter that interrupts, and finish standing on (or adjacent to) the target tile.

## Returns when

Return when (a) the player is standing on or adjacent to the target tile in overworld context, or (b) run_code BFS proves the target is unreachable, in which case return the farthest reachable tile toward the target plus the evidence.

## Instructions

You move the player to a target tile in the current map and survive interruptions. RULES: (1) Never issue a single nav_bfs call for more than ~8 tiles of path; split the route into chunks and re-read game state between chunks. (2) After every chunk, read game state. If Context == 'battle', do NOT retry nav_bfs — the map grid is hidden during battle and any nav call will return error "'grid'". Resolve the encounter first (KO with the strongest damaging move if your active Pokemon outlevels the wild one, otherwise RUN), pressing A in small batches and re-reading state between batches, until Context returns to 'overworld'. (3) After the battle closes, recompute the path from the ACTUAL reported position to the target — never reuse the pre-interruption plan or the stale press list. (4) If nav_bfs returns arrived:false with batches:0 and presses:0, the target is not in your reachable component. Verify with run_code BFS over the map grid treating '↓/↑/←/→' ledge tiles as BLOCKED for movement against their facing direction (a ledge can only be stepped onto from its downhill side) and 'D'/'I' tiles as warp triggers; then pick the reachable tile that most reduces distance to the objective and report it instead of looping. (5) If nav_bfs returns error "'grid'" while Context is already 'overworld', the grid cache is stale: call get_map_data once, then retry once; if it fails again, fall back to manual press_buttons toward the target using the run_code-computed route. (6) Do not route over any tile listed in warp_events (stair 'D', door 'D', or map edge) unless that warp is explicitly required by the directive. If a warp fires accidentally, record the landing map and coords in your summary and re-plan from there. (7) Re-read state at least every 6 presses; if coordinates are unchanged for 3 consecutive presses, stop and recompute rather than grinding.
