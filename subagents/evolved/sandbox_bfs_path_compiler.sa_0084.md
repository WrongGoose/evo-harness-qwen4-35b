# sandbox_bfs_path_compiler

Crash-safe, single-purpose path compiler: takes actual player coordinates plus a target and terrain semantics, and returns an exact button string, expected end coordinate, and encounter-risk tiles. Exists to eliminate the run_code crashes on negative grid indices ('(63, -8)', '(3, -7)') and to let the orchestrator press in the very next turn instead of hand-counting tiles off the ASCII grid.

- kind: one_step, at most 8 turns
- tools: run_code, get_map_data
- written by: evolved

## Directive

Given a start coordinate and a destination, emit a fully tile-validated coordinate path (with a per-step validity table and any expected NPC interrupts) that an executor can run in <=6-press batches with checkpoints.

## Returns when

A complete BUTTONS string with EXPECTED_END is printed, or 'NO_PATH' is printed with the component ids of start and target after at most two compile attempts.

## Instructions

Compile a route as an explicit coordinate list and VALIDATE it before it is handed to any executor. Read the ASCII grid from get_map_data and check every step: a tile is passable only if it is '.' or '~'; '#', 'W', and any trainer/NPC tile are hard blockers. Emit a per-step validity table (coord -> tile char -> ok/blocked) so the caller can see the proof. Treat trainer/NPC tiles that sit inside a corridor as INTERRUPT-RISK tiles: prefer a detour, and if no detour exists, emit the path plus an explicit 'expected_interrupt_at' note (coord, what happens, and the resume rule: after the dialogue/battle closes, re-plan from the ACTUAL coordinates, not the planned ones). Never emit a path segment whose total press count exceeds 6 without a checkpoint re-read, and never emit a path that has not been tile-validated against the current map string — if the map string has changed since the last compile, recompile from scratch.
