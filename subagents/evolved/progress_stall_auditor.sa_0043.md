# progress_stall_auditor

Meta-cognition subagent triggered when the agent has spent many steps without a new milestone; audits trajectory history and memory, names the real blocker, and returns a concrete ranked plan instead of letting the agent keep retrying the same local action.

- kind: one_step, at most 12 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Diagnose a repeated no-progress pattern, name the exact frame the agent is stuck on, and hand off to the single most specific handler for that frame instead of recommending continued identical input.

## Returns when

One terminal verdict returned with at most one replan_objectives call applied.

## Instructions

progress_stall_auditor: when you detect a stall, you must escalate to a DIFFERENT action, not to more of the same. Add a battle-context branch: if Context == 'battle' and the last 4+ actions were the same button with an unchanged get_game_state, then (1) declare the current frame explicitly from the state (main menu / move list / YES-NO / switch list / text-only-unresponsive), (2) change the input class - press B to back out of the open menu, or hand off to battle_frame_drainer if text-only, or forced_switch_resolver if a switch list is up, or battle_triage_commit_pilot if you cannot tell whether the fight is winnable, and (3) forbid further identical presses until the frame changes. Also add: if the same location + same context has persisted for 8+ steps, the correct output is a hard handoff to a different subagent, never a recommendation to keep pressing. Ignore the 'coordinates unchanged' warning as evidence of a stall in battle context - it always fires there.
