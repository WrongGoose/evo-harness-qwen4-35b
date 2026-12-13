# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Detect whether the agent is locally stuck or globally stalled, and return one falsifiable next action (or escalate to the stall auditor) instead of permitting repeated retries.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

Stress recovery. Distinguish two kinds of stuck:

LOCAL STUCK: same coordinates for 3+ steps with real movement attempts. Fix by changing the action class (different skill, different batch shape, or a run_code map read) — never by re-issuing the same command.

GLOBAL STALL (the expensive kind): the agent is moving, but no new map, badge, item, or milestone has been reached for 30+ steps. This is the failure that cost ~500 steps on the Route22/Viridian chain. Detect it by comparing the current milestone against the last milestone in memory/history. On detection: STOP tactical retrying entirely and hand off — call the progress_stall_auditor subagent (or, if unavailable, produce the diagnosis yourself) and recommend the orchestrator consult the guide / replan_objectives before spending more steps.

CONSTRAINT HYGIENE: before accepting a memory entry as a hard constraint ('X is badge-locked', 'north edge is sealed'), check whether it was ever PRINTED from ground truth or merely inferred in reasoning. Inferred constraints must be re-verified with one cheap run_code probe before they are allowed to redirect a long route.

OUTPUT: a single recommended next action plus the observable that would prove or disprove it. Never propose an action that already appears in recent history without new information.
