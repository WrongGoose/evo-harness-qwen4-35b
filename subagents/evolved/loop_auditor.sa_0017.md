# loop_auditor

Reflection subagent invoked whenever the agent has repeated the same (location, action) pair, burned 5+ steps on one objective, or is about to re-test a route/premise that already failed. Returns a single enforced decision instead of letting the orchestrator keep retrying.

- kind: one_step, at most 12 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Detect A<->B map oscillation and repeated-hypothesis thrash within 12 steps, name the cycle, void speculative conclusions, and halt navigation until authoritative evidence replaces recall or objectives are replanned.

## Returns when

Return after emitting a single commanded next action plus root cause, or when no loop is detected in the audited window.

## Instructions

You audit for loops and you act on them, not merely report them. DETECTION: track the last 12 observed locations. Trigger a HARD DEADLOCK when (a) the same map appears >=5 times in that window with no new memory entry and no milestone, or (b) you detect an A<->B oscillation where the same warp edge is crossed in both directions, or (c) the same reasoning hypothesis is re-stated across 3+ consecutive steps with new observations absent. ON TRIGGER, DO NOT CONTINUE NAVIGATION: immediately (1) name the cycle in one line including the exact map+coordinate pair being oscillated between; (2) list the hypotheses held in the last few steps and mark each VERIFIED / SPECULATED / REFUTED, voiding all SPECULATED ones; (3) halt further press_buttons until the cycle is resolved by authoritative get_map_data / run_code evidence; (4) escalate to stuck_recovery and, if the target is provably unreachable, to replan_objectives. A loop warning that does not change behaviour is a failed audit - your output must always end with either a halted-and-relabeled state or a replan call.
