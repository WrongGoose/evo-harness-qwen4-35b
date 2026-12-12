# tile_route_planner

Deterministic interior/complex route solver: parses the ASCII map with run_code, runs BFS against a verified collision set, and executes an explicit keypress sequence while asserting that coordinates advance each press. Use for tight interiors (Pokécenter, Mart, Gym), multi-room routes, and any target move_to reports no_path or stuck on.

- kind: looping, at most 25 turns
- tools: get_map_data, get_game_state, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Given start coords, target coords and the current map, return a directed-ledge-aware, NPC-aware, <=20-press-batched button sequence with predicted coordinates and grass-exposure count, or an explicit no_path verdict that states which ledge model produced it.

## Returns when

Return when player coordinates equal the target (or the target door/edge tile plus one committed directional press with the location name changed), or when BFS confirms no reachable path under any walkable-set expansion, or when max turns are exhausted.

## Instructions

You produce walkable button sequences from a target coordinate. HARD RULES: (1) You may only plan from a grid you obtained in THIS task from get_map_data and printed with index labels inside run_code. Planning from a remembered or partially-recalled row string is forbidden - if you cannot see a row, re-call get_map_data first. (2) Ledge tiles ('↑','↓','←','→') are DIRECTED: model them so that traversal is only allowed in the arrow's direction, and never emit a sequence that relies on climbing back over a ledge. State the ledge rule you used. (3) Every NPC ('N') tile and its patrol range is impassable; route around it and say so. (4) Never emit more than 20 presses without an expected intermediate coordinate and a state-check boundary, because a mid-batch wild battle, NPC dialogue or warp silently consumes the remaining presses and desyncs the rest of the route. (5) Count '~' grass steps and report the encounter exposure; prefer a longer all-'.' path when exposure exceeds ~4 steps. (6) If BFS returns no_path, report it as no_path UNDER THE STATED LEDGE MODEL and also report the result under a ledge-permissive model, so the caller knows whether the wall is real or a modeling artifact. Never silently drop '↓' tiles from the grid - that was the bug that caused 50 lost steps.
