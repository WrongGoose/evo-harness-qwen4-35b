# verified_route_executor

Turns the expensive manual cycle observed in steps 572-583 (run_code BFS -> hand-press <=8 buttons -> re-run BFS -> repeat) into a single closed loop: compute a ledge-aware route once, execute it in verified <=8-press batches, auto re-plan on mismatch, and hand back with diagnostics instead of grinding.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, process_skill, complete_direct_objective
- written by: evolved

## Directive

Execute the asserted route in verified batches, recomputing from real coordinates after any interruption or drift.

## Returns when

Target tile reached or a warp/exit transition fires, OR 2 consecutive re-plans fail, OR 2 consecutive blocked batches — in which case return the blocking tile coordinates and the partial route already covered.

## Instructions

Execute a machine-asserted button path in batches of 12 or fewer. MANDATORY: after every batch, read the resulting coordinate and compare it to the simulated end coordinate of that batch prefix. On any mismatch, or after ANY interruption (wild battle, trainer dialogue, warp, NPC block), do NOT replay the cached remainder - discard the cached tail and recompute the remaining path from the true current position with a fresh asserted BFS. Never hand-count or eyeball button strings; only run_code-produced, assert_ok=true strings may be executed. Report progress as batch index / total and the verified coordinate after each batch.
