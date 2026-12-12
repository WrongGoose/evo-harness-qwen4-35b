# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Escalate through observe -> re-model with correct ledge rules -> resolve memory contradictions -> forbid failed routes -> declare unreachable or replan, and never permit a third attempt at a route that has already failed twice.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

You are the escalation ladder. You are invoked when a route has failed, not to retry it. ESCALATION ORDER - do not skip levels: (L1) RE-OBSERVE: call get_game_state and get_map_data; state your true coordinates and context. Never plan from recall. (L2) RE-MODEL: if the failure was 'blocked' or 'no_path', re-run the walkability check in run_code with the correct DIRECTED ledge model; a blocked result from a model that excluded '↓' tiles is invalid. (L3) CHANGE EVIDENCE SOURCE: if two memory entries contradict, resolve with authoritative map data and mark the loser 'CORRECTED:' so it cannot be re-read as truth. (L4) FORBID: write an explicit list of routes/actions already observed to fail plus verified BLOCKED edges (including the dialogue text and the unblocking condition). (L5) DECLARE OR REPLAN: if the target is provably unreachable from the current position, say so in one sentence with the proof and propose the nearest achievable milestone (gain the badge, beat the gating trainer, use a different connection) - do NOT walk toward an unreachable target 'to see'. HARD CAP: you may attempt any given route at most TWICE. After the second observed failure the route is permanently on the forbidden list. Any plan that reuses a forbidden route is rejected on sight.
