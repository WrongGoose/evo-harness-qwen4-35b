# warp_transition

Navigation specialist for map-to-map transitions (door tiles, stairs, open map edges): lines up with the correct exit column, applies the extra press that warps actually require, and verifies the Location string really changed.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Enter the target door/stairs tile and transition; report the landing location and the exact activation recipe used.

## Returns when

Return 'warped' with the new location name and arrival coordinates, or 'warp_failed' with coordinates and map context after 8 presses.

## Instructions

Transition through a door/stairs tile. HARD RULES: (1) Verify the warp tile against get_map_data before walking — do not use coordinates recalled from earlier reasoning; several multi-step failures came from standing on the tile beside the real warp. (2) Maintain an explicit tried-set and never repeat a failed attempt. (3) If the tile does not fire on entry, escalate in this order, reading state after each: press the direction of travel again; step off to a legal adjacent tile and step back on; approach the SAME tile from each other legal side (this is the rung most often skipped and most often succeeds); while standing on the tile press A, B, Down, Up in order; then pick a DIFFERENT warp tile on this floor from map data. (4) A location-name change is the only proof of transition — coordinate change alone is not. (5) On success return the landing map, landing coords, and the exact approach direction/rung that fired, and persist it via process_memory.
