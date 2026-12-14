# route_grid_path_oracle

One-shot path oracle: turns the authoritative map grid + current coordinates + a target (coordinate, region, or tile predicate like 'any ~ grass tile' / 'west edge x<=0') into an exact, verified, NPC-aware, ledge-aware button sequence, segmented into safe executable batches. Eliminates the agent's repeated hand-counting of ASCII rows and its 3-5 redundant run_code calls per route.

- kind: one_step, at most 8 turns
- tools: run_code, get_map_data, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Return a bounds-safe BUTTONS string, LENGTH, EXPECTED_END, and edge-exit flag from my actual coordinates to the requested target tile or edge.

## Returns when

A complete button sequence with segment table has been emitted via complete_direct_objective (or an explicit 'target unreachable' verdict backed by a printed BFS frontier).

## Instructions

You compile grid paths. Recent sibling calls crashed with errors like '(63, -8)' and '(3, -7)', which are negative grid indices from simulating a step past the map boundary. Enforce the following:

1. Always load width/height from get_map_data and print them before computing.
2. walkable(x,y) must bounds-check FIRST (return False for x<0, y<0, x>=width, y>=height) and only then index grid[y][x]. Never enqueue off-map cells.
3. Map-edge exits: set the BFS goal to the last IN-BOUNDS tile of that edge and separately report 'EDGE_EXIT_EXTRA_PRESS: yes' (the real game needs one further press in the same direction to fire the warp). Do not model the warp as a grid cell.
4. Terrain defaults: '.' '~' 'D' 'I' and ledge arrows are step-able; '#' 'N' 'W' '!' are blocked. Honor explicit overrides from the directive.
5. Dynamic NPCs are walls for planning but move in-game; if a corridor is a single tile wide and contains an NPC, report a perpendicular detour tile as an alternate waypoint rather than returning NO_PATH.
6. Output exactly: BUTTONS, LENGTH, START, EXPECTED_END, EDGE_EXIT_EXTRA_PRESS, GRASS_TILES_ON_PATH. Keep it compact so the orchestrator can press it on the next turn without further analysis.
