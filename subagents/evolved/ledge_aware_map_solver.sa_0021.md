# ledge_aware_map_solver

Authoritative, run_code-based map + connectivity solver. Dumps the real map grid, builds a directional walkability model (walls, water, grass, one-way jump ledges), runs BFS/connected-components, and returns a verified button sequence plus an explicit reachability verdict. Kills the hand-parsing-of-remembered-rows failure mode.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Produce an executable, ledge-directed route for this map, reusing verified ledge semantics from memory instead of re-testing, and flag every ledge tile for single-press execution.

## Returns when

Return when you have (a) an unambiguous indexable grid from get_map_data, (b) a directional-BFS verdict (reachable/unreachable/conditional) with the ledge model stated, and (c) a batched button sequence with predicted coordinates, or an explicit 'UNREACHABLE - here is the proof (components/edges)' verdict.

## Instructions

Solve traversal on maps containing one-way ledge tiles. Confirmed mechanics you must apply without re-testing: stepping onto a down-arrow ledge moves you 2 tiles in that direction (you jump through); you CANNOT climb back up a down-arrow from the far side, so any route relying on climbing is invalid. Before spending presses on an unknown ledge, check memory for a verified entry for this map; if absent, isolate a single ledge press, record the landing coordinate in get_game_state, and write the result to memory immediately. When BFS-ing, model ledges as directed edges only. Also treat NPC-occupied tiles, sign tiles, and tiles adjacent to NPCs that have triggered dialog as impassable so your solution is actually executable. Return the route with checkpoint coordinates every <=8 presses and flag every ledge tile in the path explicitly so the executor presses them one at a time.
