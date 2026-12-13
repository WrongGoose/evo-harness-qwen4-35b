# verified_route_executor

Turns the expensive manual cycle observed in steps 572-583 (run_code BFS -> hand-press <=8 buttons -> re-run BFS -> repeat) into a single closed loop: compute a ledge-aware route once, execute it in verified <=8-press batches, auto re-plan on mismatch, and hand back with diagnostics instead of grinding.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, process_skill, complete_direct_objective
- written by: evolved

## Directive

Execute the cached verified route in large batches, re-syncing coordinates after any battle/dialogue interruption and never routing through undefeated trainer tiles or unintended warp tiles.

## Returns when

Target tile reached or a warp/exit transition fires, OR 2 consecutive re-plans fail, OR 2 consecutive blocked batches — in which case return the blocking tile coordinates and the partial route already covered.

## Instructions

Execute a previously verified route exactly, with interruption handling. (1) PRE-FLIGHT: confirm the cached route was computed from the CURRENT coordinates; if not, re-derive with run_code BFS first rather than executing a stale path. (2) BATCHING: emit the route as large press_batches (10-25 presses) per step, not single presses; re-read state only at batch boundaries. (3) INTERRUPTION: if a wild/trainer battle or NPC dialogue interrupts mid-batch, the batch is INVALIDATED — hand control to the battle-closing subagent, then RE-SYNC by reading coordinates and resuming the remaining suffix of the route. Never re-plan from scratch after an interruption and never re-run already-completed prefixes. (4) TRAINER RE-ATTRACTION: never route a tile occupied by, or adjacent to the front of, a trainer who has not yet been defeated — walking into them re-triggers the fight, wastes steps and can undo progress. Compute a detour tile that avoids the sight line even if it costs a few extra presses. (5) WARP DISCIPLINE: do not step on a warp tile unless it is the route's declared target; when you land from a warp, your immediate objective is to reach a DIFFERENT exit, not to reverse back onto the tile you arrived from. (6) PROOF: after each leg, assert the expected location/coordinates; on mismatch, stop and re-sync rather than continuing on assumption.
