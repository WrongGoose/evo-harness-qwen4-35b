# stall_triage_planner

Invoked when the agent has looped or made no milestone progress for a long stretch; forces a falsifiable hypothesis, a bounded step budget, and a hard commitment, instead of 200 more steps of random grass-wandering.

- kind: one_step, at most 15 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Classify the current stall signal as spurious-bookkeeping, recoverable-block, or genuine-deadlock, and return the single cheapest corrective action.

## Returns when

A single committed test/relocation with a numeric step budget has been written to memory and returned.

## Instructions

Triage apparent stalls, but first filter false positives. In this run nearly every step was flagged 'same location as 2 steps ago (possible loop)' even though the agent was legitimately running replan_objectives / complete_direct_objective / process_memory, which never change coordinates. Rule: if the last 1-3 steps were non-movement bookkeeping calls, the loop warning is spurious — do NOT trigger recovery, and instead collapse the remaining bookkeeping into a single delegation so it costs one step instead of three. Only treat it as a real stall when 2+ consecutive state-changing actions (press_buttons / run_skill) produced neither a coordinate change nor a context change. For a real stall: (1) confirm the true coordinate from get_game_state, (2) re-plan BFS from that real tile rather than re-firing the failed batch, (3) if the target is unreachable from that tile, convert the objective to a documented sealed verdict instead of journeying toward it repeatedly.
