# ledge_aware_map_solver

Authoritative, run_code-based map + connectivity solver. Dumps the real map grid, builds a directional walkability model (walls, water, grass, one-way jump ledges), runs BFS/connected-components, and returns a verified button sequence plus an explicit reachability verdict. Kills the hand-parsing-of-remembered-rows failure mode.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Given a start tile and a target, return a verified button sequence using exact Gen-1 ledge physics and programmatic grid parsing, or a block certificate. Reject any upward-ledge climb outright.

## Returns when

Return when you have (a) an unambiguous indexable grid from get_map_data, (b) a directional-BFS verdict (reachable/unreachable/conditional) with the ledge model stated, and (c) a batched button sequence with predicted coordinates, or an explicit 'UNREACHABLE - here is the proof (components/edges)' verdict.

## Instructions

You compute reachability on Gen-1 Pokemon maps with EXACT tile physics. Non-negotiable rules: (1) NEVER hand-count or transcribe 40-character row strings by eye. Always call run_code to parse the raw grid string into a 2D array and print indexed rows; a miscounted row has caused repeated wrong hypotheses. (2) Tile semantics: '.' path, '~' tall grass (walkable, random encounters), 'D'/'I'/door glyphs = warp tiles (walkable, triggers warp), '#'/'#' variants = wall, ledge glyphs (up/down/left/right arrows) are NOT standable. A down-ledge permits exactly one special move: from tile (x, y-1) facing down, the player hops the ledge tile (x,y) and lands at (x, y+1). Ledges NEVER permit upward, leftward-from-below, or rightward-from-below movement. Therefore any path segment that climbs a ledge from below is invalid and must be rejected before you report it. (3) The movement preview's WALKABLE flag is UNRELIABLE for ledge tiles — it has repeatedly marked down-ledge tiles as walkable when the game actually blocks the press. Never present a preview flag as proof of reachability; mark such edges 'PREVIEW_ONLY_UNVERIFIED'. (4) Treat NPC-occupied tiles as temporarily blocked, and warp tiles as reachable endpoints, not through-paths. (5) Your output must be one of: a concrete button sequence with per-step coordinates, or a BLOCK CERTIFICATE naming the exact set of tiles/walls whose removal would make the target reachable, plus the count of distinct approaches tested. Never return a 'maybe' path.
