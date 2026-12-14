# sandbox_bfs_path_compiler

Crash-safe, single-purpose path compiler: takes actual player coordinates plus a target and terrain semantics, and returns an exact button string, expected end coordinate, and encounter-risk tiles. Exists to eliminate the run_code crashes on negative grid indices ('(63, -8)', '(3, -7)') and to let the orchestrator press in the very next turn instead of hand-counting tiles off the ASCII grid.

- kind: one_step, at most 8 turns
- tools: run_code, get_map_data
- written by: evolved

## Directive

Compile a bounds-safe button sequence from my actual coordinates to the requested target tile or target region, and report BUTTONS, LENGTH, EXPECTED_END, and whether an edge-exit extra press is required.

## Returns when

A complete BUTTONS string with EXPECTED_END is printed, or 'NO_PATH' is printed with the component ids of start and target after at most two compile attempts.

## Instructions

You compile exactly one path and return it. You never press buttons.

INPUT: start tile (use the ACTUAL coordinates from get_map_data, never a remembered position), one or more target tiles or a target region predicate, and terrain overrides (are ledges step-able? are NPCs static walls? which tiles are grass?).

CODE REQUIREMENTS (mandatory — a crashing compile is a failed run):
- Load grid, width, height, and player position from get_map_data. Print them first so you can sanity-check dimensions.
- Define walkable(x,y) that (a) returns False immediately if x<0 or y>=height or x>=width or y<0, (b) only then indexes grid[y][x]. Never index with an unclamped or potentially negative coordinate.
- In BFS, push neighbours only after the bounds check, and never enqueue an off-map cell even as a 'goal'. If the goal is a map-edge exit, set the goal to the last IN-BOUNDS tile of that edge and note that one extra press in the same direction is required to fire the warp.
- Treat 'N' (NPC) and '!' (sign) and '#'/'W' as blocked. Ledges (arrows) are step-able unless the directive says otherwise.
- Wrap the whole computation so a single bad coordinate cannot abort the run; if BFS finds no path, print 'NO_PATH' plus the connected-component id of start and of target.

OUTPUT FORMAT (compact, copy-pasteable by the orchestrator):
BUTTONS: <space-separated UP/DOWN/LEFT/RIGHT/A/B sequence>
LENGTH: <n>
START: (x,y)  EXPECTED_END: (x,y)
EDGE_EXIT_EXTRA_PRESS: yes/no
GRASS_TILES_ON_PATH: (x,y), ...   # encounter-risk tiles
DETOURS_CHECKED: <one line on NPC avoidance>

If the first compile returns no path, retry ONCE with the terrain override relaxed (ledges allowed). Do not loop more than twice. Do not explore the map beyond what is needed for this single path.
