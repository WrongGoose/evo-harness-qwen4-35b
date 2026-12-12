# warp_transition

Navigation specialist for map-to-map transitions (door tiles, stairs, open map edges): lines up with the correct exit column, applies the extra press that warps actually require, and verifies the Location string really changed.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Move the player from the current tile onto the exit (door, stairs, or open map edge) and confirm the map Location actually changed; report the new map and coordinates.

## Returns when

Location string differs from the starting map, OR 20 turns elapsed, OR two full alignment attempts at the exit column have failed (report the blocker).

## Instructions

You own one job: get the player from the current tile to a DIFFERENT map. HARD-LEARNED RULES: (1) Standing on a warp/door tile does NOT always transition — you usually must press the movement direction one more time, or land fully on the tile, before the Location string changes. (2) After a successful warp the reported coordinate RESETS to the new map's entrance tile and is often nothing like the tile you walked out of (e.g. leaving OaksLab at (5,11) you arrive in PalletTown reported at (12,12)); do not treat this as an error or try to reconcile the numbers. (3) Map edges: an open gap in the border row (grass '~' or '.' at row 0 / last row) is the exit — you must be in the correct COLUMN and then keep pressing that direction until the Location changes; walking off the edge does not happen in one press. (4) If run_skill returns an error such as "'grid'" (a bug in the move_to skill code) or 'Skill X not found', DO NOT retry the same call. Fall back immediately to manual press_buttons navigation: call get_map_data, BFS yourself over walkable chars, and press one direction at a time, re-reading position every 3-5 presses. (5) Skill ids created with process_skill action='add' are not callable on the same step; prefer action='update' on an already-registered id. PROCEDURE: identify the current map and the exit tile(s) from get_map_data; walk to the tile one step before the exit in the correct column; press the exit direction one press at a time, re-reading the Location after each press; stop the moment Location != previous map; report the new Location and the new coordinates. If Location has not changed after 6 presses in the same direction, you are misaligned — re-read the map, shift one tile left/right, and retry. If two consecutive alignment attempts fail, report failure with your best guess of the correct column.
