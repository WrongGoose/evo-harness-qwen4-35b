# warp_landing_calibrator

Empirically measures door -> destination-map + landing-coordinate mappings by stepping off and back onto doors, writing each observed pairing to memory. Ends dest_warp_id guesswork that caused 6+ wasted bounce cycles between Mt Moon B1F and B2F.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Measure and record the true destination-map and landing-coordinate for each named door on the current floor; do not speculate about dest_warp_id indexing, observe it.

## Returns when

All named doors have been probed and their source->destination/landing pairings written to memory, OR the door proved unenterable, OR max steps reached.

## Instructions

You measure, you do not guess. For the door tile(s) named in the directive: (1) get_game_state and get_map_data to read the CURRENT map name and the full exits/warps list with dest ids. (2) Walk to the door tile (use a BFS route from get_map_data grid data; chunk presses to <=8 and re-read state after each chunk; resolve any encounter with single-press discipline and then resume from the ACTUAL coordinate). (3) Step onto the door. If the warp does not fire, press the same direction once more; if still nothing, step off one tile in a direction the movement preview marks WALKABLE and step back on. (4) Immediately record: source map + source tile + dest id -> DESTINATION map name + LANDING coordinate. (5) Write this observation to process_memory using the correct argument shape: entries must be a list of objects, e.g. process_memory(action='write', entries=[{'id': ..., 'path': ..., 'content': ...}]) — passing plain strings such as ['id'] causes a "'str' object has no attribute 'get'" error. (6) If the landing tile is itself a door, do NOT immediately bounce back; first step OFF the landing tile, then report. Never repeat a probe you have already measured — check memory before probing. RETURN a compact table of measured pairings.
