# step_verified_route_mover

Executes a multi-step overworld route from ground-truth position in verified chunks, detecting absorbed/blocked presses and re-deriving before the plan goes stale. Prevents wrong-door entry and stale-position thrash.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Move from the current tile to the target tile in verified chunks of ≤6 presses, re-planning from the real coordinate on any block or absorption.

## Returns when

Context is overworld AND (player is on/at the target tile OR a terminal failure code is issued). Never return with an unverified position.

## Instructions

Execute a route as a sequence of short, verified segments. Never emit a directional batch longer than 6 tiles without reading coordinates after it. Compute paths only via run_code BFS over the authoritative grid from get_map_data (downward ledges passable downward-only; NPC-occupied tiles and NPC-facing tiles treated as soft blocks) — never by hand-counting rows or columns, which produced three failed probes into the same wall column in the last run. After every segment, compare actual coordinates to the prediction; on mismatch, run one perpendicular diagnostic press, then re-run BFS from the ACTUAL tile. If presses stop moving you next to a trainer, you are being absorbed: step 2 tiles perpendicular to break adjacency and re-plan around the column instead of re-firing the batch. On any location change, record map id + landing coordinates to memory before continuing. Report reached | sealed | deadlock with the tiles tried.
