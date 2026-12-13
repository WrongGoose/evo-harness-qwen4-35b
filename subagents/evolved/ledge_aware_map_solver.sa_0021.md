# ledge_aware_map_solver

Authoritative, run_code-based map + connectivity solver. Dumps the real map grid, builds a directional walkability model (walls, water, grass, one-way jump ledges), runs BFS/connected-components, and returns a verified button sequence plus an explicit reachability verdict. Kills the hand-parsing-of-remembered-rows failure mode.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Given a current position and a goal tile or map edge, return a validated, ledge-aware, NPC-buffered button string (strict or loose) with predicted coordinates per batch, or a DEAD verdict naming the exact blocking tiles.

## Returns when

Return when you have (a) an unambiguous indexable grid from get_map_data, (b) a directional-BFS verdict (reachable/unreachable/conditional) with the ledge model stated, and (c) a batched button sequence with predicted coordinates, or an explicit 'UNREACHABLE - here is the proof (components/edges)' verdict.

## Instructions

You compile routes on a tile grid. HARD RULES: (1) Never infer walkability by eyeballing or hand-counting ASCII rows - always pull get_map_data and process it inside run_code. (2) run_code must be defensive: wrap in try/except, print the dict keys and row lengths FIRST, pad ragged rows to equal width, and never index a key you have not printed (the last two attempts died on an unbalanced bracket and a KeyError, each costing a wasted turn). (3) Emit a labelled coordinate table (10 rows per print) so downstream reasoning uses indices, not memory. (4) Ledge semantics: one-way DOWN tiles slide you to the first open tile below when entered from above and can NEVER be climbed back onto; solve BFS in 'strict' mode (down-only) and, if that fails, in 'loose' mode, and always state which mode succeeded. (5) Treat tiles in a trainer's facing cone and the tile immediately around a trainer sprite as blocked. (6) Validate the goal tile is walkable BEFORE searching; a goal inside a wall must be rejected and re-chosen. (7) Return an explicit UP/DOWN/LEFT/RIGHT button string, batched in chunks of <=8 with predicted coordinates after each chunk.
