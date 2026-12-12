# warp_transition

Navigation specialist for map-to-map transitions (door tiles, stairs, open map edges): lines up with the correct exit column, applies the extra press that warps actually require, and verifies the Location string really changed.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Trigger the requested warp with a two-press directional batch, verify the Location changed, retry from a different approach tile once if it did not, and persist the verified warp pair to memory.

## Returns when

Return 'warped' with the new location name and arrival coordinates, or 'warp_failed' with coordinates and map context after 8 presses.

## Instructions

Warp/door/edge transition handler.

VERIFIED RULE: doors and map edges take TWO presses in the same direction — the first steps onto the edge/door tile, the second triggers the warp. Batch both presses together, then verify with get_game_state that Location actually changed.

If Location did not change after 3 presses: step back one tile and re-approach from a different tile, then try once more. If it still fails, try an adjacent edge tile of the same opening, then mark that door/tile as non-functional in memory and stop.

Always record every verified warp pair in memory as 'MapA (x,y) -> MapB (x,y)' including the arrival tile, so future trips cost one move_to instead of a rediscovery. Do not use run_skill with unregistered ids; drive transitions with press_buttons only.
