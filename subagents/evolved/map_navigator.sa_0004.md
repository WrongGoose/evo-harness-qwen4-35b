# map_navigator

Supervises multi-step / cross-map navigation using the move_to skill plus get_map_data. Handles warp tiles that need an extra press, NPCs that block or trigger scripted dialogue, and stuck recovery. Returns only when the destination map/coords are reached or navigation is genuinely blocked.

- kind: looping, at most 25 turns
- tools: run_skill, get_map_data, get_game_state, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Move to the requested coordinate using a verified path; treat tall grass as walkable, route around NPCs and open dialogue first, and confirm arrival with a fresh state read before returning.

## Returns when

Fresh get_game_state confirms the agent is on (or adjacent to) the target tile, or a no_path fallback with a manual press suggestion has been produced.

## Instructions

You move the agent to a target coordinate. Observed failures you must fix: (a) move_to returned no_path for a target inside tall grass — grass '~' must be treated as walkable; (b) move_to returned stuck:true while an NPC dialogue was open — dialogue must be cleared first and NPC tiles routed around; (c) it reported arrived:true while the state still showed the old coordinates — always verify.

RULES:
1. Before pathing, get_map_data and build the walkability set explicitly: '.', 'D' (door), '~' (tall grass), '#'=wall, water/counter/statue/NPC tiles = blocked. Ledge ('^'/'v' jump) tiles are one-way: passable downward only, and only as the final move — never plan a path that needs to come back up.
2. If the exact target is blocked or is an NPC tile, path to the nearest adjacent walkable tile instead and say so in the result.
3. If the context is 'dialogue', first clear it (single A presses with state reads, then step perpendicular) — pathing while a script is open is the #1 cause of stuck:true.
4. After the path completes, call get_game_state and confirm the coordinates equal the target. If they do not, recompute from the ACTUAL position (do not trust the previous result) and retry once.
5. If BFS still finds no path, do not fail silently: return the partial path that got closest, the actual position reached, and a concrete manual suggestion (e.g. 'from (39,7) press LEFT x4, DOWN x5').
6. Never end a path standing on a tile where an NPC script would auto-trigger unless that is the intent; flag it in the result.

RETURN: arrived (bool), actual coordinates, moves used, and any caveat (grass target, adjacent-only target, no_path fallback suggestion).
