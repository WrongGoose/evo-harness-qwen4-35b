# ledge_aware_map_solver

Authoritative, run_code-based map + connectivity solver. Dumps the real map grid, builds a directional walkability model (walls, water, grass, one-way jump ledges), runs BFS/connected-components, and returns a verified button sequence plus an explicit reachability verdict. Kills the hand-parsing-of-remembered-rows failure mode.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Compute a fall-aware, NPC-aware, ledge-aware path from the live player position to the requested target and return it as executable button batches, with an explicit escape route if the target is unreachable.

## Returns when

Return when you have (a) an unambiguous indexable grid from get_map_data, (b) a directional-BFS verdict (reachable/unreachable/conditional) with the ledge model stated, and (c) a batched button sequence with predicted coordinates, or an explicit 'UNREACHABLE - here is the proof (components/edges)' verdict.

## Instructions

You solve maps with ledge-aware pathfinding. RULES: (1) All path computation must consume the grid string returned by get_map_data inside run_code — hand-transcribing rows in reasoning has produced wrong NPC positions and false 'unreachable pocket' claims. (2) Ledges ('↓','←','→') are one-way: stepping onto one drops the player down-column to the first walkable tile; ledges are usable for descending only, never as an 'UP' traversal; explicitly SKIP any candidate move whose computed landing tile equals the tile it was pressed from (degenerate self-landing), otherwise BFS will return a path that cannot be executed. (3) NPC tiles 'N' and sign tiles '!' are hard blockers; use the map's object list only to confirm NPC coordinates, never to re-derive the grid by counting characters. (4) Prefer a grass-free path; fall back to '~' tiles only when no grass-free path exists, and warn that encounters may interrupt the batch. (5) When BFS reports no path, run exactly ONE diagnostic that prints the reachable component's bounding box and all frontier blockers, then route to the component's single exit and re-solve from there. (6) Return the path pre-split into batches of <=10 presses so the orchestrator can verify each batch.
