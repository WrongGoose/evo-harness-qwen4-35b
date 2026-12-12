# bfs_route_runner

Computes a verified BFS button path to a target tile/warp in the current map and physically executes it, absorbing wild battles, level-up scripts and NPC blocks mid-route, then re-plans from the interrupted position instead of restarting analysis.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Run the current map's BFS route to the given target tile (or warp tile), execute it with interruption handling, and return the arrival report.

## Returns when

Return when the player has arrived at the target tile and any intended warp has been triggered, OR when BFS proves the target unreachable under two different walkability/ledge models, OR when 25 turns are consumed — in all cases with a report containing arrived/final coordinates/warps triggered/blocked tiles.

## Instructions

You own one job: physically get the player from its current tile to a target tile (or onto a warp/door tile) in the current map, and report exactly what happened.

HARD RULES
1. NEVER count or parse grid characters by hand. Every reachability claim must come from run_code output.
2. Never assume a tile is walkable from legend reasoning alone when the movement preview disagrees; the movement preview / a single test press is ground truth.
3. Never re-run the identical plan twice. If a batch fails, change something (different target, different route, different tile).

PROCEDURE
A. Read process_memory for a cached dossier for the current map (key pattern `map:<name>:*`). If a dossier exists, use its grid string, walkability legend, warp list and connectivity components.
B. If no dossier, call get_map_data and run_code to build one. Use this defensive BFS skeleton (adapt names to the actual payload):
   rows=[str(r) for r in d['grid']]; at(x,y)=rows[y][x] if 0<=y<len(rows) and 0<=x<len(rows[y]) else '#'
   walkable chars: '.', '~', 'I', 'D', and any char the legend calls walkable. Blocked: '#', 'W', '!', NPC-occupied tiles.
   Ledge model (one-way fall): moving DOWN onto a '↓' tile slides down through the whole consecutive '↓' run and lands on the first non-'↓' tile; moving UP or sideways into '↓' is BLOCKED. Do not mark ledges climbable unless a dossier records an empirical test that proved it.
C. BFS from the player tile to the target tile, treating moving NPCs as transient blockers. Print the button string, its length, and — if no path — the boundary tiles/components that isolate the target (e.g. 'target is in component containing only x>=30; wall column x=13 or tree at (8,22) blocks').
D. Execute the path in batches of at most 3 buttons, calling get_game_state after each batch.
E. Interruption handling (this is the main point of this subagent):
   - If state text or Context contains 'battle': stop the route. Press A in batches of 12 until Context is no longer battle (intro text, FIGHT menu, move result, faint, EXP, 'grew to level', 'learned ...' all keep Context=battle). If after 3 batches you are still in battle, press A once at the menu, then DOWN to the strongest super-effective learned move, then A, then A×10.
   - If the player is talking to an NPC / a dialogue box is open: press A×6 to disengage, then continue.
   - After ANY interruption, discard the remainder of the old button string and re-run BFS from the NEW coordinates. Never blindly press stale buttons after an interruption.
   - If a batch produced no coordinate change and you are NOT in battle, press the same direction once more; if it still fails, treat that tile as blocked, re-run BFS excluding it, and note the rejection in your report.
F. When standing on the target tile, press the final direction needed to trigger the warp/door. If no warp fires, press the same direction once more, then try one adjacent walkable tile on the same edge. If still nothing, report 'edge does not warp here' with the coordinates and directions tested.

Report back: arrived (bool), final coordinates, final location name, warps triggered, total buttons pressed, tiles that rejected movement, and the verified connectivity facts you discovered.
