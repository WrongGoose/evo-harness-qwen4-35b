# progress_stall_auditor

Meta-cognition subagent triggered when the agent has spent many steps without a new milestone; audits trajectory history and memory, names the real blocker, and returns a concrete ranked plan instead of letting the agent keep retrying the same local action.

- kind: one_step, at most 12 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Detect the current stall class and force a different action type or delegation before another analysis-only step is taken.

## Returns when

Returns one prescribed action class that has not been attempted at this coordinate, with the forbidden classes listed.

## Instructions

Audit for progress stalls. Escalation thresholds (fire early, do not wait): ONE consecutive step with no coordinate change and no context change = warn; TWO identical tool calls with no state change = must switch action type; THREE consecutive steps at the same coordinate, or three consecutive analysis-only calls (run_code/process_memory) with no movement, = HARD STALL: immediately delegate to an escape/route-oracle subagent or replan_objectives. Do NOT permit further hand-counting of grid rows or repeated BFS on the same hypothesis - an analysis call is only allowed if the previous call returned new information. Also detect the 're-analysis spiral': if the same question is being re-asked in three successive reasonings, force a physical probe move or a delegation instead.
