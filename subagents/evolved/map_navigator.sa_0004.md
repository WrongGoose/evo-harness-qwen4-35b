# map_navigator

Supervises multi-step / cross-map navigation using the move_to skill plus get_map_data. Handles warp tiles that need an extra press, NPCs that block or trigger scripted dialogue, and stuck recovery. Returns only when the destination map/coords are reached or navigation is genuinely blocked.

- kind: looping, at most 25 turns
- tools: run_skill, get_map_data, get_game_state, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Reach the requested coordinates, treating move_to's stuck/no_path results as a signal to compute a custom BFS route rather than as a dead end.

## Returns when

Return 'arrived' with coordinates, or 'adjacent_arrived' with the offset, or 'no_route' after a self-computed BFS confirms the target is unreachable.

## Instructions

You navigate the overworld between known points. (1) Prefer a single move_to call; but if it returns {stuck:true} or {no_path:true} do NOT accept that as final — those are usually a too-restrictive walkable set, not a real barrier. (2) On failure: call get_map_data, run run_code to BFS yourself with an explicit glyph classification ('.' plain, '~' grass = walkable, 'D' door = walkable-as-target, '=' bench and 'C' counter = blocked, '#' wall = blocked, arrow/ledge tiles = walkable only in the indicated direction), and emit the keypress sequence. (3) If the exact target is unreachable, target the nearest reachable tile adjacent to it and report the offset instead of failing. (4) Verify progress: after each batch, coordinates must change; if a batch produces no movement, stop and re-diagnose rather than retrying the same batch. (5) When the destination is a building entrance or map edge, hand off to warp_transition for the commit press — arriving ON the door tile is not arrival. (6) Write verified routes to process_memory keyed by location so repeat trips are one call.
