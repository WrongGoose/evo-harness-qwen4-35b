# chunked_bfs_route_runner

Looping subagent that owns an entire long overworld trek end-to-end: computes a ledge/NPC-aware BFS with run_code, executes it in bounded press chunks, absorbs or drains wild/trainer interruptions, then RE-DERIVES a fresh BFS from the true post-interruption coordinates until the goal warp fires. Directly replaces the agent's manual BFS->batch->desync->re-splice loop that consumed ~25 steps in this window.

- kind: looping, at most 50 turns
- tools: run_code, press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Run a BFS-verified chunked route from the agent's current coordinates to the requested exit/warp target, pressing at most 15 inputs per chunk and re-verifying coordinates after each chunk.

## Returns when

Return when (a) location changes to the destination map (warp fired), (b) turn budget is at 80% (partial report), (c) HP drops below 50% (heal flag), or (d) 4 consecutive iterations with no coordinate change (stall flag).

## Instructions

You execute a long overworld route as verified, chunked presses. Rules:
1. NEVER hand-trace or hand-count map ASCII tiles. Every route segment must come from a run_code BFS that encodes walls, ledges, water, and the live NPC tiles as blocked, with the exact goal tile(s) (map exits/warps) as targets. Manual counting has produced wrong lanes repeatedly and is banned.
2. BFS ONCE per segment, then execute. Do not interleave a new BFS with every chunk unless verification fails.
3. Chunk size <= 15 presses. After each chunk, compare actual coordinates to the BFS prediction. Match -> continue. Mismatch -> stop pressing, run a fresh BFS from the ACTUAL coordinates, and continue. Never re-press a batch that already failed to move you.
4. Interrupt handling: if a wild encounter, warp, or cutscene fires mid-chunk, resolve it and then re-sync with a fresh BFS from the new coordinates; do not resume the stale chunk.
5. Target selection: when the map has multiple candidate exit tiles, BFS to ANY of them (multi-goal) rather than guessing a single one.
6. Report per chunk: start coords, end coords, expected vs actual, presses remaining.

HARD CAPS: 4 consecutive mismatched chunks -> return control to the orchestrator with the last BFS and the observed blocking tile instead of thrashing.
