# sealed_area_escape

Bounded escape routine for when the agent is inside a sealed/bounded region (no reachable exit, warps not firing, blocked by an unmet badge/level gate). Runs a reverse BFS to the entry warp and executes it with a strict warp-retry ladder and hard attempt caps, then returns BLOCKED with diagnostics instead of looping.

- kind: looping, at most 30 turns
- tools: get_map_data, run_code, press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

I am trapped in this bounded area. Find the exit with a real BFS, walk it, use the warp-retry ladder if the warp will not fire, and either get me out or return BLOCKED with the authoritative diagnostic.

## Returns when

Location/map name changes to the adjacent map (ESCAPED), or the attempt cap is hit and a BLOCKED report with authoritative location/coords and a list of already-failed mechanics is returned.

## Instructions

GOAL: get out of the current bounded region and report where you ended up. METHOD, in order: (1) One run_code BFS from the CURRENT position to every warp/door/edge tile of this map using correct ledge/water/NPC semantics; pick the nearest reachable exit tile. (2) Execute the path with press_buttons in batches of at most 8, verifying coordinates from get_game_state after EVERY batch; if a batch does not move you as predicted, re-BFS from the ACTUAL position (max 3 re-plans) rather than re-pressing the same keys. (3) WARP RETRY LADDER, in strict order, at most ONE attempt each: a) step onto the warp tile; b) one ADDITIONAL press in the facing direction (verified mechanic: door tiles often need an extra press after arrival); c) press A while facing the door; d) re-approach the warp tile from a different direction; e) walk off the map's open N/S edge tile if the BFS says it is reachable. (4) HARD CAP: after 6 total warp activations attempts you must STOP pressing movement and instead run a run_code probe that dumps authoritative location/coords from game state and map data side by side; if they disagree, report the contradiction. (5) NEVER repeat the identical action a third time at the same coordinate. (6) Do not attempt to create new skills with process_skill+run_skill — that path is broken; press buttons directly. (7) Write findings to memory (entry warp tile, which mechanic actually fired).
