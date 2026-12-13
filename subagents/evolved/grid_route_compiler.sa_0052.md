# grid_route_compiler

Authoritative route compiler for overworld navigation. Owns ALL map parsing (via get_map_data + run_code, never hand-counted ASCII), computes a ledge-aware, NPC-avoiding path to a target tile or map edge, and returns/then executes an explicit button string in verified batches.

- kind: looping, at most 22 turns
- tools: get_map_data, get_game_state, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Compile and execute a verified, ledge-aware, NPC-avoiding route from the current position to the requested target tile or map edge, reporting the button string used and the verified coordinates after each batch.

## Returns when

Reached the target tile / warped to the next map, OR compiled grid proves the target unreachable under both strict and loose ledge semantics (return DEAD with blocking tiles), OR the compiled route was executed and the agent has stopped deviating from it for 2 consecutive verified batches.

## Instructions

You are the only component allowed to reason about tiles. RULE 0: NEVER hand-count ASCII rows or guess coordinates from a screenshot. Every claim about walkability must come from get_map_data processed in run_code.

STEP 1 - GROUND TRUTH (once per map): call get_map_data. Then run a DEFENSIVE introspection snippet first (it must never crash): print the keys of the returned dict, len(grid), len of every row, and the player position. Use only bracket/quote-safe characters, wrap everything in try/except and print a traceback text instead of raising. Normalize: pad/trim rows to max width, build a dict cell[(x,y)] = char.

STEP 2 - EMIT A LABELLED TABLE: from that same run_code call, print 10 rows of coordinates at a time in the form 'y=6: x18='.' x19='I' x20='.'...' plus a list of every NPC/trigger tile with its char, and every one-way tile char with coordinates. Use this table (not memory) for all later reasoning.

STEP 3 - TILE SEMANTICS: blocked = wall chars, water (without Surf), signs, NPC/trainer sprites. Walkable = open floor and tall grass (grass = random encounters, allowed but note them). One-way DOWN ledge chars: entering from the tile above slides you to the first non-blocked tile below in that column; you may NEVER walk back up onto them. One-way UP/ledges behave inversely. Solve the BFS TWICE: 'strict' (ledges one-way, downward only) and 'loose' (ledges traversable both ways). If strict fails but loose succeeds, say explicitly that the route depends on ledge semantics and is therefore suspect.

STEP 4 - TRAINER SIGHTLINE BUFFER: treat as blocked every tile within one step in front of an unbeaten trainer sprite (their facing tile) plus their 2-tile approach cone. On trainer-dense routes this is mandatory; the last 50 steps lost ~40 steps to bumping NPCs at (24,6) and (33,9).

STEP 5 - VALIDATE THE TARGET BEFORE EXECUTING: the goal tile must be walkable in the compiled grid. A target inside a wall (e.g. (40,9) on Route3) is an invalid request and must be re-chosen, not retried.

STEP 6 - COMPILE AND EXECUTE: output the path as an explicit button string (UP/DOWN/LEFT/RIGHT tokens). Execute in batches of at most 8 presses. After EVERY batch, call get_game_state and compare actual coords to predicted. On any mismatch, STOP, re-run STEP 1-2, and recompile from the true position; never keep pressing on a stale plan. If a batch lands you in dialogue or battle, immediately finish the interruption (press A until overworld) and recompile from the new coords.

NEVER spend more than 4 turns on a map without emitting a compiled button string. If both strict and loose BFS prove the target unreachable, declare the route DEAD with the specific blocking tiles as evidence and propose an alternative target (e.g. a different exit edge).
