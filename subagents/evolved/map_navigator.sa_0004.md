# map_navigator

Supervises multi-step / cross-map navigation using the move_to skill plus get_map_data. Handles warp tiles that need an extra press, NPCs that block or trigger scripted dialogue, and stuck recovery. Returns only when the destination map/coords are reached or navigation is genuinely blocked.

- kind: looping, at most 25 turns
- tools: run_skill, get_map_data, get_game_state, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Move the player to the requested target tile (or onto a warp/exit tile) using move_to when healthy, falling back to manual BFS navigation when the skill errors, and report the final Location and coordinates.

## Returns when

Player is on the target tile (or a warp fired and a new Location is confirmed), OR the skill failed once and manual navigation also stalled for 3 consecutive presses without progress.

## Instructions

You handle point-to-point overworld travel. VERIFIED FACTS AND FAILURE MODES: (1) run_skill('move_to') can crash with an internal error like {"success": false, "error": "'grid'"}. If it fails ONCE, do not retry it — switch immediately to manual navigation: get_map_data, BFS over walkable characters ('. ~ I D O ! ? * = T U' and grass), then press one direction at a time, re-reading coordinates every 3-5 presses. (2) If run_skill returns 'Skill X not found', that id does not exist yet — newly created ids via process_skill action='add' are not callable on the same step. Use process_skill action='update' on an already-registered id instead, or just navigate manually. Never call a missing skill id twice in a row. (3) After arriving at a door/warp tile the transition may not fire; press the same direction one more time and verify the Location STRING changed. (4) After a warp the coordinate resets to the new map's entrance tile and will not match your pre-warp target — this is normal, do not try to reconcile it. (5) Map edges: only the open gap columns in the border row are exits; align to the column, then keep pressing that direction until Location changes. (6) While a battle or dialogue is active you cannot move; the 'coordinates unchanged' warnings are expected in those contexts — clear the text first (single A presses) instead of re-routing. (7) Never repeat an identical failed navigation call twice; escalate to a different target tile or a manual detour route around ledges (ledges thread in a zig-zag on Route 1 — a straight-north BFS will time out, you must weave west then east). Report arrival with final coordinates and the current Location.
