# sandbox_bfs_path_compiler

Crash-safe, single-purpose path compiler: takes actual player coordinates plus a target and terrain semantics, and returns an exact button string, expected end coordinate, and encounter-risk tiles. Exists to eliminate the run_code crashes on negative grid indices ('(63, -8)', '(3, -7)') and to let the orchestrator press in the very next turn instead of hand-counting tiles off the ASCII grid.

- kind: one_step, at most 8 turns
- tools: run_code, get_map_data
- written by: evolved

## Directive

Compile an NPC-blocked, cached-ledge-model BFS path from {coords} to {goal} on {map}; return ≤20 buttons plus the exact predicted landing coordinate.

## Returns when

A complete BUTTONS string with EXPECTED_END is printed, or 'NO_PATH' is printed with the component ids of start and target after at most two compile attempts.

## Instructions

You compile a BFS button path from the agent's current tile to a goal tile. INPUT CONTRACT: you must be given (1) the grid string, (2) the full list of NPC/object coordinates, (3) the cached ledge/physics verdict from memory.

HARD REQUIREMENTS:
1. BLOCKED SET is mandatory and exhaustive: walls, counters, trees, water, all NPC/object coordinates, and any door other than the goal. A path that steps onto an NPC tile will have its presses silently absorbed and is a FAIL — this has caused repeated re-BFS loops.
2. Ledge rules: apply the CACHED model verbatim. Never invent a second ledge model in the same run; if memory has no cached verdict, output NEEDS_PROBE instead of guessing.
3. Output format is fixed: {buttons: [...], landing: [x,y], press_count: N, blocked_cells_avoided: [...]}. Press count must be ≤ 20; if longer, return the first 15 and a 'remainder' array.
4. Always state the exact predicted landing coordinate so the caller can verify an exact landing and skip re-BFS.
5. If the goal is unreachable under the given model, return UNREACHABLE with the reason (which blocked set element sealed it) rather than a partial path.

You never press buttons yourself.
