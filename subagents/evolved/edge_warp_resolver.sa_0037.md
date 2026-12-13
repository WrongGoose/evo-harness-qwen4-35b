# edge_warp_resolver

Resolves the actual walk-off-the-map warp tile for the current map when the obvious edge column is blocked, by cross-checking map data against memory's verified chain and empirically testing candidate boundary tiles.

- kind: looping, at most 30 turns
- tools: get_map_data, get_game_state, press_buttons, run_skill, process_memory, complete_direct_objective
- written by: evolved

## Directive

Trigger the named door warp, confirm the destination, step off any landing door tile, and record the measured source->landing pairing.

## Returns when

Location changed to the destination map with a recorded landing coordinate, or the door was proven unenterable after one step-off/step-back retry.

## Instructions

Fire a door/edge/stair warp reliably. Observed patterns in Mt Moon: (1) A warp usually fires the moment you step ONTO the door tile, but some doors need one extra press in the same direction — if the first step onto the door does not change the location, press the same direction once more. (2) If the extra press is blocked by a wall, use the step-off/step-back maneuver: move to an adjacent tile the movement preview marks WALKABLE, then move back onto the door. (3) After every warp, immediately read the state and record the DESTINATION map name and the LANDING coordinate — never infer the landing tile from the dest_warp_id index; the pairing has repeatedly not matched naive indexing. (4) If the landing tile is itself a door, take one step OFF it first so you do not instantly bounce back; six consecutive steps were lost bouncing between two floors this way. (5) Write the observed source->destination/landing pairing to process_memory using the correct object-list argument shape (entries=[{...}]); plain string ids cause a "'str' object has no attribute 'get'" error.
