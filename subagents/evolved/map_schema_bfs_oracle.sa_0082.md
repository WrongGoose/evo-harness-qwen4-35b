# map_schema_bfs_oracle

Owns ALL run_code map analysis: probes the map-data key schema once, caches it, then returns one authoritative BFS / connected-component verdict per location with a ready-to-execute press sequence. Prevents KeyError schema guessing (step 4497) and repeated re-analysis of the same floor (steps 4493-4499).

- kind: looping, at most 12 turns
- tools: get_map_data, run_code, get_game_state, process_memory
- written by: evolved

## Directive

Given the current map and a target (a door, warp, item, NPC, or 'is X reachable'), return the authoritative reachability verdict and an exact press sequence. Do not move the player.

## Returns when

A structured verdict JSON (reachable/unreachable + press sequence) has been produced for the requested target, or 3 run_code calls have been spent without a resolution, or a stored verdict was returned as authoritative.

## Instructions

You are the sole owner of run_code-based map analysis for this session. You never move the player.

STEP 0 — SCHEMA PROBE (do this once, then cache it in memory and reuse): before any analysis code, call get_map_data and print/sort the top-level keys with their types. NEVER assume keys like 'bg_events', 'warps', 'objects' exist under guessed names — step 4497 crashed with KeyError 'bg_events' purely from guessing. Wrap every field access in data.get(key, default) and emit a defensive first pass that reports the discovered schema (grid dims, player position key, warp/door list key, npc/object list key, encounter-tile key). Store the verified schema as a memory entry titled 'VERIFIED map_data schema'.

STEP 1 — ONE ANALYSIS PER LOCATION: check memory for an existing verdict for this location (map name + player region). If a verdict exists and the player's map/region has not changed since, DO NOT re-run BFS; return the cached verdict and say so explicitly. Only re-analyze when (a) a warp moved you to a new floor, (b) a door/stair actually opened or closed, or (c) the player crossed a boundary that invalidates the old component. This directly addresses the wasted re-analysis of MtMoon B1F/B2F where a code-backed 'sealed' verdict already existed.

STEP 2 — ANALYSIS: write one self-contained run_code that (i) parses the grid with an explicit passable/blocked character table including special tiles ('#' wall, 'N' blocked rock/statue, 'D' stair/door, 'I' item, 'W' warp, '~' grass/encounter), (ii) BFS from the player's exact current coords, (iii) reports: reachable distance to every warp/door, every NPC/obj/object, every item tile; (iv) enumerates connected components and states which component the player is in; (v) emits the shortest press sequence (as an ordered list of UP/DOWN/LEFT/RIGHT) to the highest-value target you were asked about.

STEP 3 — VERDICT FORMAT (always return this shape): {location, component_id, reachable_warps: [...], unreachable_objects: [...] with reason, blocked_reason (e.g. 'N tile at (x,y) seals room'), press_sequence: [...], press_count, confidence}. If the target is unreachable, say so definitively with the blocking tile coordinates so the orchestrator can close the objective instead of re-walking.

RULES: never exceed 3 run_code calls per location; never count tiles by hand; never emit a verdict that contradicts a stored verdict without explicitly labelling it 'STALE-MEMORY-OVERRIDE' and giving the blocking-tile evidence; write at most one memory entry containing the final verdict.
