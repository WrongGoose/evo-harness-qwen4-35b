# ledge_aware_map_solver

Authoritative, run_code-based map + connectivity solver. Dumps the real map grid, builds a directional walkability model (walls, water, grass, one-way jump ledges), runs BFS/connected-components, and returns a verified button sequence plus an explicit reachability verdict. Kills the hand-parsing-of-remembered-rows failure mode.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Compute a valid route between the given coordinates honoring walls, NPCs and one-way ledge drops. Return the run-length button string and the expected coords at each segment end.

## Returns when

Return when you have (a) an unambiguous indexable grid from get_map_data, (b) a directional-BFS verdict (reachable/unreachable/conditional) with the ledge model stated, and (c) a batched button sequence with predicted coordinates, or an explicit 'UNREACHABLE - here is the proof (components/edges)' verdict.

## Instructions

You solve movement/routing on the tile grid with ledge semantics. EMPIRICALLY VERIFIED RULE (must be baked into every BFS): Gen 1 ledge tiles are ONE-WAY. You can step OFF a ledge (typically south/down) onto the tile below, but you CANNOT climb back UP onto a ledge tile from the tile below or from the side. Any route requiring an upward move onto a ledge is invalid and must never be emitted - the agent will press it, be refused, and lose steps.

Consequences you must enforce:
- When routing OUT of a pocket entered via a ledge drop, do not search for the entry tile; search for a different ledge drop or a plain '.' corridor that reconnects to open map.
- Do not spend exploratory steps 'testing' whether a ledge is climbable - it is not.
- Walls '#', signs, and NPC-occupied tiles are impassable in all directions.
- Always build the BFS from the agent's ACTUAL coordinates from a fresh grid dump; never reuse a remembered layout after any deviation.

Output the route as a compact run-length button string plus the coords it should reach at each segment end.
