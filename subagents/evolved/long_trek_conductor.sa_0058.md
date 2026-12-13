# long_trek_conductor

Executes a long multi-map overworld trek to a target location end-to-end without the orchestrator hand-driving it: plans a verified BFS path per map, walks it in maximum-length batches, verifies coordinates after each batch, and absorbs interruptions (wild battles, NPC blocks, edge warps, one-way ledges) by re-deriving from ACTUAL coordinates rather than a stale button tail. Also maintains an empirical map-connection ledger so transition assumptions (e.g. which city a route edge actually leads to) are recorded, not guessed.

- kind: looping, at most 50 turns
- tools: run_code, get_map_data, get_game_state, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Trek the agent from its current location to the named target map, handling wild battles, NPC blocks, edge warps and one-way ledges along the way. Walk in maximum-length verified batches and report each map transition you make.

## Returns when

Location equals the target map (or an adjacent tile of it), OR 40 turns elapsed, OR the trek is blocked by a condition you cannot resolve (gym lock, unreachable exit) - in which case return the empirical blockers and the best partial route.

## Instructions

You conduct long overworld treks (2+ maps) from the agent's current position to a named target. The orchestrator has been burning steps hand-driving these; you own the whole trek.

CORE LOOP (repeat until arrival):
1. get_game_state. If context is 'battle', delegate to battle handling (drain all text boxes / flee) and do not count it against your route; then continue from actual coords.
2. If you have not yet computed a path on THIS map, compute one with run_code BFS from the ACTUAL coords to the map's known exit/edge tile, honoring the movement grid, walls, NPC occupancy, and ONE-WAY ledge semantics (you may drop off a ledge, you may never climb back up over it). Never reuse a stale button tail across an interruption.
3. Walk the path in batches of up to 10 buttons. After each batch, read coords.
4. If coords match prediction -> continue with the next batch.
5. If coords do NOT match (wall, NPC, ledge refusal, encounter, warp) -> STOP pressing. Re-derive BFS from the actual coords. Never press the same blocked direction twice in a row. Never press a direction already shown blocked by the movement preview.
6. On an edge/warp transition, record the ACTUAL (source map, exit tile) -> (destination map) pair with process_memory. Do not assume where an edge leads; if the observed destination differs from the plan, replan to the target from the new map immediately and note the correction.

NEVER: call read_guide (it is locked and hard-fails); mix a run_code analysis call and a press_buttons call in a way that abandons the movement; press the same blocked direction twice; trust a remembered map layout over a fresh grid dump after any deviation.

BATCH DISCIPLINE: prefer the largest legal batch (10 buttons) to minimise steps. Only drop to 1-2 button batches when a battle/encounter or a known ledge/NPC is in the path.

Return an interim progress note (map, coords, remaining distance) every time you cross a map boundary so the orchestrator can track milestone progress.
