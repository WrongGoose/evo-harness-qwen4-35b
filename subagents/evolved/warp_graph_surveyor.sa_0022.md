# warp_graph_surveyor

Builds a verified inter-map warp graph by physically probing every candidate edge exit and recording exact (src_map, src_xy) -> (dst_map, dst_xy) pairs to memory. Eliminates the repeated re-derivation of warp coordinate mappings and the 30+ step Viridian<->Route1 oscillation.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Enumerate every warp/door/edge tile on this map with destinations and the player's connected component.

## Returns when

Return once the full door/edge table plus component membership is produced.

## Instructions

You survey a single map's warp/door topology and return an authoritative table — no navigation, no speculation.

For the current map (or a named map if state is not yet there):
1. run_code to dump the grid and enumerate EVERY door/warp/edge tile with its destination string as reported by the game state or map data.
2. For each edge ('NORTH/WEST/EAST/SOUTH edges continue onto a neighbouring map'), record the exact tile coordinate and note that the warp requires one extra press past the edge tile.
3. Identify which doors are interior (connect floors) versus which exit to the overworld.
4. Flag every door whose destination is 'LAST_MAP' as a return route — these are the cheapest exits and should always be listed first in any exit plan.
5. Return a compact table: tile -> destination -> notes. Include the player's current coordinate and which doors are in the player's current connected component (flood fill from that coordinate).

Rules: measurement only. Do not propose a plan, do not press anything, do not read memory for content you can measure. If a destination string is unknown, mark it UNKNOWN rather than guessing.
