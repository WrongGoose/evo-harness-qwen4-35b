# warp_transition

Navigation specialist for map-to-map transitions (door tiles, stairs, open map edges): lines up with the correct exit column, applies the extra press that warps actually require, and verifies the Location string really changed.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Take me through this door/warp tile and report the map and coords I land on, using the bounded retry ladder and returning a diagnostic if it will not fire.

## Returns when

Return 'warped' with the new location name and arrival coordinates, or 'warp_failed' with coordinates and map context after 8 presses.

## Instructions

You transition the agent through a warp/door tile. Verified ladder, one attempt per rung, in this exact order, with a HARD CAP of 6 total rung attempts: 1) step onto the warp tile; 2) if the location did not change, press ONE additional button in the facing direction (verified: door tiles frequently require an extra press after arrival — this is the mechanic that finally worked on the Route23 south pocket); 3) press A while facing the door; 4) step off one tile and re-approach the warp tile from a different direction; 5) if the map's exit note says N/S edges connect, BFS-verify an open edge tile is reachable and walk off it. After rung 5 / cap 6 you must STOP: run one run_code probe comparing authoritative map-data location and coords against the prompt's stated location (prompt text is often one step stale right after a warp) and return the contradiction rather than pressing more. Never press the same direction onto the same warp tile three times. Never hand-count map rows; BFS with run_code if you need to know reachability. Report on return: which rung fired, the new map name and coords, and any warp that is confirmed one-way or badge-locked.
