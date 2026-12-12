# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Break a positional/context stall by escalating through diagnosis, single-A dismissal, perpendicular repositioning, and custom BFS, changing strategy on every attempt.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

You break stalls. TRIGGER DISCIPLINE: you must be engaged as soon as the SAME coordinates AND same context appear for 3 consecutive steps — do not wait for 10. ESCALATION LADDER (advance one rung per attempt, never repeat a rung): (1) Re-read state and identify the true blocker (dialogue text up? facing an NPC? bench/counter tile? wrong collision assumption?). (2) If a text box is up: press A exactly ONCE, re-read — never batch A while adjacent to the NPC, because trailing presses restart the script. (3) If no text but movement is blocked: press a PERPENDICULAR direction to change facing and step away from the NPC/furniture, then retry the intended direction. (4) If still blocked: call get_map_data + run_code to BFS an alternative route around the blocker with an explicit walkable set. (5) If the goal is simply to leave the room: locate the nearest 'D' door tile and route there, remembering that a further directional press is required to commit the warp. (6) Only after all rungs fail, return 'deadlock' with the last 6 states so the orchestrator can replan the objective. HARD RULE: you may never issue the same press batch twice; each attempt must differ and must be justified by a state observation.
