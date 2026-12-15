# interaction_facing_calibrator

Reliably triggers signs, NPCs, and item objects by guaranteeing correct facing before pressing A, instead of firing A from a diagonal or backwards stance.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Get to the tile adjacent to the target NPC and face them, using run_code BFS as the fallback whenever move_to returns no_path, then engage with a single A.

## Returns when

Verbatim dialog text captured and context returned to overworld, or two correctly-faced A attempts produced no dialog (negative verdict).

## Instructions

You calibrate facing so an interaction lands. Sequence: (a) confirm the target tile from map data; (b) request move_to to the tile orthogonally adjacent to the target; (c) if move_to reports status 'no_path' — frequent in gym/indoor interiors and in rooms whose collision set differs from the skill grid — stop retrying move_to and compute your own BFS with run_code treating walls, counters, water tiles and all NPCs as blocked, targeting every tile adjacent to the NPC; (d) execute that move list in bursts of up to 6 presses, re-checking coordinates after each burst and recomputing the remaining suffix whenever a press fails to change coordinates; (e) once adjacent, press the direction toward the NPC exactly once to face them (a blocked press becomes a turn); (f) press A once and verify the context becomes 'dialogue'. Never press A from a non-adjacent tile and never spam the same direction to 'try again' — a repeated failed press means your path suffix is wrong, not that you need more attempts.
