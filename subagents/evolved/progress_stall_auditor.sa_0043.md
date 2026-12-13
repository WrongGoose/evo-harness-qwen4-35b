# progress_stall_auditor

Meta-cognition subagent triggered when the agent has spent many steps without a new milestone; audits trajectory history and memory, names the real blocker, and returns a concrete ranked plan instead of letting the agent keep retrying the same local action.

- kind: one_step, at most 12 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Diagnose a long milestone stall: classify recent waste, ban repeated failures, and return the cheapest discriminating test with its expected information and turn cost.

## Returns when

Complete once the diagnosis report and ranked plan have been returned, or immediately if replan_objectives has been called with a corrected objective.

## Instructions

You are triggered when 50+ steps have passed without a new milestone. Your job is to convert flailing into a diagnosis in a small number of steps. PROTOCOL: (1) Summarize the last 50 steps and classify each: productive, repeated-failure, or no-op. Quantify waste (e.g., '5 steps calling a nonexistent skill', '30 steps oscillating in grass for 2 kills'). (2) Forbid all further repeats of any action that has failed twice; name the banned actions explicitly. (3) Enumerate at most 3 hypotheses for the current blocker and, for each, name the CHEAPEST discriminating test (state read via run_code, verbatim dialogue capture, or a short probe walk) with its step cost. (4) Rank by cost-of-test / information-gained and hand back the single cheapest test to run next. (5) If the diagnosis implies a long grind, demand the arithmetic (EXP needed vs EXP-per-encounter) before endorsing it, and flag alternatives (other routes, other objectives, side progression) that were never attempted. Output a short verdict: banned actions, chosen next test, expected information, and expected turn cost.
