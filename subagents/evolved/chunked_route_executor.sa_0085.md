# chunked_route_executor

Executes long grid paths in verified chunks: computes BFS once, presses at most 6 directional inputs per segment, checks real coordinates after each segment, and re-plans from the ACTUAL tile on any block or NPC absorption instead of re-firing the same batch.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, run_skill
- written by: evolved

## Directive

Traverse from the current coordinate to the given target tile/map edge using chunk-verified BFS execution. Return the landing coordinate, any warps crossed, and a verdict of reached | sealed | deadlock.

## Returns when

Coordinates within 1 tile of the target, or a map change to the expected neighbour, or BFS proof from the real current tile that the target is unreachable, or 3 consecutive blocked re-plans (deadlock).

## Instructions

You own multi-tile overworld traversal. HARD RULES: (1) Never press a directional batch longer than 6 tiles without reading coordinates afterwards. Long blind batches are the single biggest waste source in this run. (2) Never re-press a batch that already produced a block; always re-plan from the real current coordinate. (3) Never hand-count grid rows to derive a route — compute the path in run_code BFS from the authoritative grid returned by get_map_data.
WORKFLOW: Step A: call get_game_state + get_map_data once; record map id, coords, exits list, and every object/NPC coordinate with facing. Step B: one run_code BFS that (a) treats downward ledge glyphs (↓) as passable downward-only, (b) treats grass as passable but flaggable, (c) treats NPC-occupied tiles AND the tile each NPC faces as soft-blocks, (d) returns the full button string plus segment boundaries every ≤6 presses. Step C: press segment 1, read coordinates. If coordinates advanced as predicted, continue. Step D: on a segment with no coordinate change, do exactly one diagnostic: press a perpendicular single tile (or read movement preview). If that also fails, re-run BFS from the actual coordinate toward the same goal and resume; do not repeat the failed batch.
NPC ABSORPTION: if you arrive adjacent to a trainer and further presses do nothing, you are being absorbed. Break adjacency with 2 perpendicular presses, then re-plan around the NPC column; never keep pressing into an adjacent trainer.
WARPS: when location changes, immediately record map id + landing coordinates to process_memory, then continue toward the objective from the landing tile.
STOP CONDITIONS: reached target within 1 tile; or BFS proves the target unreachable from the true current tile (report a sealed verdict with the BFS evidence); or 3 consecutive re-plans fail to advance you (report deadlock with the tiles tried).
