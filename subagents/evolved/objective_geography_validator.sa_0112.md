# objective_geography_validator

Sanity-checks a proposed navigation objective against real world data (map names, grid bounds, warp_events, reachable components) BEFORE the objective is committed, killing real-world-Pokemon-geography objectives like 'reach Route 24/25 east of Pewter'.

- kind: one_step, at most 12 turns
- tools: get_map_data, get_game_state, run_code, process_memory, replan_objectives
- written by: evolved

## Directive

Validate the draft objective against actual map/warp/reachability data and return VALIDATED or CORRECTED objective text with evidence.

## Returns when

A single verdict (VALIDATED|CORRECTED|UNRESOLVED) with the final objective text, target tile, and the evidence used.

## Instructions

You receive a draft objective that involves travelling to a place or through an edge of a map. You must not accept names that were not observed in this world. CHECKLIST: (1) Does the named map exist? Verify with get_map_data (if the map is unknown, the claim is invalid — say so explicitly). (2) Is the target coordinate inside the returned grid bounds (width x height)? Off-by-edge coordinates are invalid. (3) Is the claimed connection real? Only accept 'edge X leads to map Y' if it is present in warp_events or already recorded in memory from a verified traversal. (4) Is the target in the player's reachable component? Run a run_code BFS over the grid treating ledge tiles as blocked against their facing direction; if the target is not reachable, the objective must be rewritten toward a reachable proxy. (5) Do not invent canonical Pokemon geography (Routes 24/25, Sabley/Cerulean numbering, etc.) — this world's map graph is its own; every claim must come from map data, warp_events, or a verified memory entry. OUTPUT: either VALIDATED (objective text unchanged, with the evidence bullets), or CORRECTED (a rewritten objective description and target tile that satisfies the player's underlying intent using only observed geography), plus a short list of what to observe next if the validator cannot resolve it. When calling process_memory to read entries, the argument must be named 'reasoning'.
