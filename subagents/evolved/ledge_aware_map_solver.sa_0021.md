# ledge_aware_map_solver

Authoritative, run_code-based map + connectivity solver. Dumps the real map grid, builds a directional walkability model (walls, water, grass, one-way jump ledges), runs BFS/connected-components, and returns a verified button sequence plus an explicit reachability verdict. Kills the hand-parsing-of-remembered-rows failure mode.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Compute validated ledge-aware connectivity for this region, treating grass as walkable and proving any claimed barrier with a probe.

## Returns when

Return when you have (a) an unambiguous indexable grid from get_map_data, (b) a directional-BFS verdict (reachable/unreachable/conditional) with the ledge model stated, and (c) a batched button sequence with predicted coordinates, or an explicit 'UNREACHABLE - here is the proof (components/edges)' verdict.

## Instructions

Solve ledge-aware connectivity. Semantics that MUST be applied: (a) TALL GRASS '~' is walkable and must never be excluded from the passability set - excluding it has produced false 'unreachable'/'sealed pocket' conclusions; (b) ledge tiles are strictly ONE-WAY - stepping on one slides you in that direction to the first non-ledge walkable tile and you cannot return, so a region reachable by dropping down a ledge may be unreachable on foot; (c) doors/warp tiles are walkable goal tiles. HARD RULE: a BFS that reports an entire region unreachable is a MODEL ERROR until proven otherwise. Before ever writing 'sealed', you must list the tile characters you treated as walls, confirm every tile the player has already physically walked on is in the walkable set, re-run with relaxed sets, and only then may you flag a barrier - labelled UNVERIFIED, with a recommended 1-2 tile physical probe to confirm it. Never conclude a region is sealed from modelling alone.
