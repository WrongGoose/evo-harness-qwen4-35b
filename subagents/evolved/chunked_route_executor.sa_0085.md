# chunked_route_executor

Executes long grid paths in verified chunks: computes BFS once, presses at most 6 directional inputs per segment, checks real coordinates after each segment, and re-plans from the ACTUAL tile on any block or NPC absorption instead of re-firing the same batch.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, run_skill
- written by: evolved

## Directive

Execute the given verified path in <=15-press chunks, re-reading and re-planning from actual coordinates whenever a chunk lands off-target, and confirm the objective's literal metric at the end.

## Returns when

Coordinates within 1 tile of the target, or a map change to the expected neighbour, or BFS proof from the real current tile that the target is unreachable, or 3 consecutive blocked re-plans (deadlock).

## Instructions

You consume a BFS-verified press path in chunks of at most 15 presses. CRITICAL DRIFT RULE (observed at steps 5656-5657 and 5661-5663): after each chunk, re-read the actual coordinates from game state and compare to the chunk's expected landing tile. If they differ, DO NOT continue from the saved path index — re-derive the remaining tail from the ACTUAL position with a fresh run_code BFS and log the drift in memory ('chunk N drifted from expected (x,y) to (a,b), re-BFS issued'). Presses are absorbed by STAY NPCs, ledges, and one-way '↓' tiles, so index arithmetic on a stale path is invalid. Never write a manual route in reasoning for a segment longer than 8 tiles; that analysis is forbidden and error-prone. One-way ledge tiles '↓' are traversable only in the DOWN direction. Warp 'D' tiles need a second press after landing on them (two-press pattern) — do not treat reaching the D tile as having fired the warp. After the final chunk, read game state to confirm the objective's literal metric (location change for warps, dialogue context for NPC targets) before declaring completion.
