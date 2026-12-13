# bfs_route_runner

Computes a verified BFS button path to a target tile/warp in the current map and physically executes it, absorbing wild battles, level-up scripts and NPC blocks mid-route, then re-plans from the interrupted position instead of restarting analysis.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

From the current coordinates, BFS to the target tile/map exit and drive the character there in verified batches, re-planning from actual position on any mismatch, returning arrival or a precise blocker report.

## Returns when

Return when the player has arrived at the target tile and any intended warp has been triggered, OR when BFS proves the target unreachable under two different walkability/ledge models, OR when 25 turns are consumed — in all cases with a report containing arrived/final coordinates/warps triggered/blocked tiles.

## Instructions

Compute ONE ledge-aware BFS route with run_code and then EXECUTE it to completion in this same invocation — never return an unexecuted plan. Movement model: walkable '.', '~', 'D', 'I'; down-arrows are one-way jumps (can descend, cannot climb up) and this is already verified — read it from memory rather than re-testing. Treat NPC tiles, sign tiles, and any tile adjacent to an NPC you have already had dialog with as impassable. Execute in batches of at most 8 presses, each batch ending at a known checkpoint; after every batch call get_game_state and compare actual coords to expected. On mismatch, immediately re-BFS from the ACTUAL coordinates (max 2 re-plans). Never press a batch that crosses an unverified ledge tile — isolate that single press and observe the landing. Stop and report the blocking tile after 2 consecutive 'coordinates unchanged' results. On success, save the route to memory as (map, from, to) so it can be replayed rather than recomputed.
