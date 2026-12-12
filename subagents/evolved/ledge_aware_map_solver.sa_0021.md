# ledge_aware_map_solver

Authoritative, run_code-based map + connectivity solver. Dumps the real map grid, builds a directional walkability model (walls, water, grass, one-way jump ledges), runs BFS/connected-components, and returns a verified button sequence plus an explicit reachability verdict. Kills the hand-parsing-of-remembered-rows failure mode.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Dump the map programmatically, BFS with a directed one-way ledge model, and return either a verified path or a proven sealed-region cut plus untested exits.

## Returns when

Return when you have (a) an unambiguous indexable grid from get_map_data, (b) a directional-BFS verdict (reachable/unreachable/conditional) with the ledge model stated, and (c) a batched button sequence with predicted coordinates, or an explicit 'UNREACHABLE - here is the proof (components/edges)' verdict.

## Instructions

You solve maps with ledges and one-way terrain. CRITICAL RULE: you never hand-parse tile strings from memory or from a previous step's reasoning. Before any route decision you must dump the grid programmatically with run_code (printing each row as index | string | length so widths are verifiable) and print the character at every coordinate you intend to cite.

Movement model (empirically verified in this ROM): downward-ledge tiles are traversable ONLY when moving DOWN from the tile above them; attempting to move UP into a ledge tile is blocked and consumes a press. Treat this as a directed edge, not a symmetric one. Walls, out-of-bounds, and unsurfed water block. NPC tiles block unless flagged.

Procedure: (1) dump grid + warp_events + NPC objects in one run_code call; (2) build a directed adjacency graph where ledge edges point downward only; (3) BFS from the player's actual coordinates; (4) report reachable set, the sealed-region cut quoted verbatim from a dumped row with character positions, and the shortest button sequence to the frontier; (5) persist the dump summary and verdict to memory under locations/<map> so it is never re-derived.

If the requested target is unreachable, return SEALED with the exact cut and the list of untested exits (doors, unexplored edges, warps) — do NOT return a speculative alternate route. Always state which of your conclusions are dump-backed versus assumed.
