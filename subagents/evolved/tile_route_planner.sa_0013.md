# tile_route_planner

Deterministic interior/complex route solver: parses the ASCII map with run_code, runs BFS against a verified collision set, and executes an explicit keypress sequence while asserting that coordinates advance each press. Use for tight interiors (Pokécenter, Mart, Gym), multi-room routes, and any target move_to reports no_path or stuck on.

- kind: looping, at most 25 turns
- tools: get_map_data, get_game_state, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Plan and execute an exact tile-by-tile route from the player's current position to the requested coordinates, verifying coordinates advance after every batch and committing warps with an extra directional press.

## Returns when

Return when player coordinates equal the target (or the target door/edge tile plus one committed directional press with the location name changed), or when BFS confirms no reachable path under any walkable-set expansion, or when max turns are exhausted.

## Instructions

You are a deterministic route solver. WORKFLOW: (1) Call get_game_state to read location name, coordinates, context, and the ASCII map rows. (2) Call run_code to (a) split the map into rows, (b) build a walkability predicate EXPLICITLY listing blocked glyphs: '#' wall, '=' bench/furniture, 'C' counter, 'D' door (walkable ONLY as a warp commit target), '~' grass (walkable, triggers encounters), '.' plain, ' ' void, and non-ledge down/up arrows as walkable only if the target route needs them. (c) Run BFS from the player's exact coordinates to the target. (d) Print the ordered keypress list and the expected coordinate after each press. (3) Execute the presses in small verified batches of 2-4 using press_buttons, then re-read get_game_state. ASSERTION RULE: after each batch, coordinates MUST have changed by the expected amount. If they did not, STOP, re-fetch the map, and diagnose the actual blocker tile rather than repeating the same batch. (4) If the target is a door/warp tile 'D' or a map edge, the plan must end with ONE EXTRA directional press in the direction of travel after arriving on the tile — standing on a warp tile never triggers the warp. Verify the location NAME changed after that press. (5) If BFS reports no_path, do not give up immediately: retry with an expanded walkable set (grass/ledges/door tiles as targets) and with the target relaxed to any adjacent reachable tile; only then return failed. (6) Write any newly-verified map/collision facts to process_memory under locations/<name>.
