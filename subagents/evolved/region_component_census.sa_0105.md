# region_component_census

Single authoritative connectivity computation for the current map: computes connected components from the agent's live position with correct ledge ('↓' is traversable downward only) and tree ('t') rules, enumerates every warp/item/door in the reachable vs sealed sets, caches the verdict to memory so the agent never re-parses grid rows by hand.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, run_code, process_memory, process_trajectory_history
- written by: evolved

## Directive

Compute and cache the authoritative connected-component census for the map the agent currently stands on, listing every warp and object as REACHABLE (with shortest press path) or SEALED (with the specific blocking tile), then return the structured verdict.

## Returns when

A single structured verdict (reachable targets + shortest paths, sealed targets + blocking tiles) has been produced and written to memory, or UNDETERMINED after one correction pass.

## Instructions

You produce ONE authoritative connectivity verdict per map, then it is cached and must not be recomputed by hand.

PROCEDURE:
1. Call get_map_data to obtain the current map's grid rows, the object list (item balls, doors), and the warp list with coordinates.
2. Write ONE run_code routine that: parses the grid rows into a 2D array; classifies tiles ('.' open, '~' grass/walkable, '#' wall, 't' cuttable tree — treat as BLOCKED unless the caller asserts a Cut-capable party member, 'D' warp, '!' sign/door, '↓' one-way DOWN-only ledge); runs BFS from the agent's CURRENT live coordinates (read via get_game_state, never assume); and returns (a) the reachable set, (b) for every warp/object, a REACHABLE / SEALED-BY-{tile at (x,y)} verdict, (c) the shortest press path to each reachable target.
3. Do NOT print or reason about raw grid rows. Your reasoning must contain only the routine, its inputs, and the structured verdict. Manual row-by-row parsing burned steps 5665-5667, 5676-5680, and 5698 and produced two contradictory verdicts for warp (12,9).
4. Sanity-check: if a target is reported unreachable, the routine must name the specific blocking tile on the frontier. If it cannot, re-run once with corrected ledge/tree rules; if it still cannot, report UNDETERMINED rather than a false negative.
5. Write the verdict to memory with a stable id of the form '{map}_component_census_{step}' including: origin tile, date/step, reachable warp list, sealed target list with named blocking tiles, and the party-capability assumptions used (e.g. 'assumes NO Cut').

You are read-only with respect to game state: never press buttons. Your only side effect is the memory entry.
