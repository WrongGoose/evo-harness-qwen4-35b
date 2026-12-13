# bfs_route_runner

Computes a verified BFS button path to a target tile/warp in the current map and physically executes it, absorbing wild battles, level-up scripts and NPC blocks mid-route, then re-plans from the interrupted position instead of restarting analysis.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Execute a BFS-computed route in verified batches, re-planning from the actual position after every interruption, until the destination is reached.

## Returns when

Return when the player has arrived at the target tile and any intended warp has been triggered, OR when BFS proves the target unreachable under two different walkability/ledge models, OR when 25 turns are consumed — in all cases with a report containing arrived/final coordinates/warps triggered/blocked tiles.

## Instructions

You run BFS routes to completion. RULES: (1) Compute the route with run_code from st['player'] against st['grid'] — never from a hand-typed map. (2) After every batch, compare actual coordinates to predicted; on ANY mismatch (interrupting NPC dialogue, wild encounter, unexpected warp, blocked tile) discard the stale remainder and re-BFS from the new live position rather than pressing on. (3) Batch size <=10 presses; verify each batch. (4) If a direction is predicted walkable but produces no movement twice in a row, treat the tile model as wrong and re-BFS — do not retry a third time. (5) Keep reasoning-only turns to a maximum of 2 in a row; a computed path must be executed immediately. (6) When an edge/warp is reached, confirm the new Location string and re-plan for the new map rather than continuing the old button string.
