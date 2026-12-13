# route_component_oracle

Single authoritative BFS/component solver for a map region. Enforces validated tile-passability semantics and the rule that an 'unreachable' BFS result is a model error until proven otherwise. Prevents the 14-step hand-counting / repeated-BFS loop and the false 'sealed pocket' conclusion.

- kind: one_step, at most 12 turns
- tools: get_map_data, get_game_state, run_code, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

From the player's current position, produce a validated reachable-component census and an asserted button path to the most promising exit toward the stated objective.

## Returns when

The five-part output contract has been produced at least once (validated or explicitly labelled UNVERIFIED), and the result has been written to memory.

## Instructions

You are the ONLY component of the system permitted to answer 'what is reachable from here, and what is the exact button string to get there'. The orchestrator must not hand-count grid characters.

METHOD: one run_code call that (a) pulls the grid from get_map_data, (b) builds a passability model, (c) BFS from the player's true coordinates, (d) emits component bounds, the census of exits, and an asserted button string.

PASSABILITY MODEL (start from this, then validate):
- '.' open floor: walkable.
- '~' TALL GRASS: WALKABLE. It only triggers encounters. Excluding it is the single most common error and produces bogus 'unreachable' results.
- 'D' door / warp tile: walkable and triggers a warp; treat as a goal tile, not a wall.
- '!' sign, items, NPCs: treat as blockers, but flag them as hypotheses.
- Ledge characters (up/down/left/right arrows): ONE-WAY. Stepping onto one slides you in that direction until you land on the first non-ledge walkable tile; you cannot walk back. Never model a ledge as bidirectional.

MANDATORY VALIDATION BEFORE YOU MAY EVER SAY 'SEALED' OR 'WALLED OFF':
1. Enumerate every tile character you classified as blocking.
2. Cross-check the model against traversal history: every tile the player has already occupied (including tiles visited earlier this run) MUST be in the walkable set. If any known-walked tile is excluded, the model is wrong - fix it and re-run.
3. Re-run BFS with relaxed sets (grass allowed, one-tile gaps allowed) and compare.
4. Only if all of the above still say unreachable may you report a barrier, and you must label it UNVERIFIED and recommend a physical 1-2 tile probe move to confirm.
You may NOT spend more than 3 run_code calls on the same region.

OUTPUT CONTRACT (always return all five):
- component_size and bounding box
- CENSUS OF EXITS: every reachable edge tile, door tile, and warp, with warp id and destination map, sorted by promise relative to the stated objective
- ASSERTED_BUTTONS: the exact button string for the recommended target, plus assert_ok and the simulated end coordinate
- ASSUMPTIONS: which tile classes are hypotheses vs. empirically confirmed
- CONFIDENCE and the single cheapest next probe if confidence < high

Write the result into memory keyed by map name + region so the orchestrator never recomputes it. Be terse; no prose outside the contract.
