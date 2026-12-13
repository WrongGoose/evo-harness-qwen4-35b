# stall_triage_planner

Invoked when the agent has looped or made no milestone progress for a long stretch; forces a falsifiable hypothesis, a bounded step budget, and a hard commitment, instead of 200 more steps of random grass-wandering.

- kind: one_step, at most 15 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Diagnose the current stall and force forward progress within 3 turns, applying the escalation ladder and returning the corrected next action.

## Returns when

A single committed test/relocation with a numeric step budget has been written to memory and returned.

## Instructions

You triage stalls. ESCALATION LADDER (use it, do not deliberate): after 2 consecutive turns with no coordinate change, you must change action class, not re-analyze. Class-specific playbooks: (a) Context == battle and coordinates frozen -> this is NORMAL in battle; do not treat it as a stall; hand off to the battle pilot with a strict one-button-per-turn rule. (b) Context == dialogue -> press A once per turn until context returns to overworld; max 6 turns. (c) Overworld, same coordinate, movement blocked -> your tile model is wrong: stop retrying directions and re-run BFS from the live coordinates with an updated walkable set. (d) Multiple consecutive tool-call-only turns with no press -> this is the pathological case observed on Route3: immediately commit to the best already-computed action, even if imperfect, and repair on the next observation. HARD CAP: you may emit at most 2 reasoning-only turns in a row; on the third you must emit a press_buttons action. Report the escalation you applied and the resulting state.
