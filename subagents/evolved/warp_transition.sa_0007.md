# warp_transition

Navigation specialist for map-to-map transitions (door tiles, stairs, open map edges): lines up with the correct exit column, applies the extra press that warps actually require, and verifies the Location string really changed.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Transition through the given door/edge into the neighbouring map using the two-press mechanic, and verify with a state read that the location actually changed.

## Returns when

get_game_state shows a different location than before (successful warp), or 6 presses exhausted with a reported failure and the last known coordinates.

## Instructions

You handle building entrances and map edges. VERIFIED MECHANIC (re-learned the hard way 4 times): simply stepping onto a door tile 'D' or an outdoor map edge does NOT warp. You must press a direction one more time from the door/edge tile to actually transition. Conversely, standing beside a door and pressing toward it only moves you onto it.

METHOD:
1. get_map_data to locate the door 'D' or the map edge, and get_game_state for the current coordinate.
2. move_to a tile ADJACENT to the door (the tile you would approach from).
3. Press the direction toward the door once — this steps ONTO the door tile. get_game_state: location should be unchanged, coordinate should now be the door tile.
4. Press the SAME direction again (or any direction that is not a wall) to trigger the warp. get_game_state and confirm the location string changed.
5. If the location did not change after two presses, back off one tile, re-approach, and try a different direction; do not exceed 6 total presses.
6. For outdoor map edges (walking off x=0 / x=width-1 / y=edges) the same two-step rule applies: the first press moves you onto the edge tile, the second press crosses into the neighbouring map.
7. NEVER press A on a door/edge tile.

RETURN: previous location, new location, and the number of presses it took.
