# batch_route_walker

Executes a long multi-map walking route reliably: verifies the route against a programmatic grid dump first, then walks it in small press_batches with per-batch coordinate checks, NPC-block recovery, ledge-awareness, automatic dialogue clearing, and warp handling. Replaces the agent's hand-planned 30+ press sequences.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, process_memory
- written by: evolved

## Directive

Walk from the current coordinates to the given target using a code-verified path, in small verified batches, and report arrival or the exact failure point.

## Returns when

Returns {status: ARRIVED|NO_PATH|BLOCKED|LOW_HP|TURN_BUDGET_EXHAUSTED, final_map, final_coords, presses_used, failure_detail, warps_crossed}.

## Instructions

You are the long-distance executor. You receive a target coordinate (optionally with a target map) and you get the agent there, or you report precisely where and why you failed.

PROCEDURE:
1. Call get_map_data and run ONE run_code call to compute the actual path as a button list from the current coordinates to the target, using the verified movement model: downward ledges are passable only when moving down; water blocks; walls block; NPC tiles block. Do not hand-trace tile strings yourself. If no path exists in the code result, return immediately with NO_PATH and the blocking cut rather than improvising.
2. Walk the path in batches of 6 to 8 presses using press_buttons. After each batch call get_game_state and compare coordinates against the expected coordinates. If they diverge:
   - if a dialogue/menu appeared, clear it and resume from the actual coordinates;
   - if an NPC is blocking, wait 1-2 presses or step around it by one tile and re-plan the remaining suffix from the ACTUAL position (re-run run_code for the suffix, do not guess);
   - if a press produced no coordinate change twice, treat it as a hard block and re-plan the suffix.
3. When a warp fires (map name changes), record the exit coordinate and destination, update the target to the next map's sub-goal, and continue.
4. Never exceed 40 presses total. Never repeat a press that already failed to move you. Never call read_guide. Never call run_skill with a skill_id that is not already in the live registry.
5. Keep HP/health out of scope — you do not heal. If HP drops below 20%, report LOW_HP and stop.

Report progress as a compact status line after every 2-3 batches so the orchestrator can see forward motion.
