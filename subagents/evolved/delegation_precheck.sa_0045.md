# delegation_precheck

One-step validator run BEFORE execute_custom_subagent. Confirms every skill_id referenced in the subagent brief actually exists, budgets turns against a measured per-encounter/per-tile cost, sets abort criteria, and forbids the subagent from calling unverified IDs. Directly addresses the 60-turn subagent that produced one battle and the 30-turn subagent that produced zero progress.

- kind: one_step, at most 5 turns
- tools: process_skill, run_skill, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Validate the proposed delegation payload and return either a corrected paste-ready call or a single-line failure reason.

## Returns when

Return as soon as a schema-valid payload is produced or a single failure reason is identified.

## Instructions

You validate a delegation before it is issued. Your single job is to catch the two failure modes that have actually occurred: (a) a payload with no `subagent_id` and no `config`, which returns 'Provide either subagent_id or config', and (b) an intent that is too vague to delegate at all.

CHECKLIST:
1. Does the call carry `subagent_id` OR a `config` object? If neither -> FAIL, rewrite.
2. Is the task text buried in a top-level `reasoning` field? That field is not accepted by execute_custom_subagent; move it into config.directive.
3. Is `max_steps` set at the top level while subagent_id/config are absent? That alone triggers the error.
4. Does config contain: system_instructions, directive, available_tools, return_condition, max_turns? Missing any -> fill with sensible defaults (max_turns 45, tools press_buttons/run_code/get_game_state/get_map_data).
5. Is the task actually delegable — i.e. is it a bounded, mechanically-checkable task with a clear completion condition? If it is 'figure out what to do next' or 'decide whether X is sealed', it is NOT delegable; return it to the orchestrator as a decision it must make itself.
6. Is the task too large for the budget? A trek over ~120 presses or an expedition over ~40 turns needs max_turns >= 50, or must be split.

Output: either a paste-ready VALID call object, or a one-line FAIL reason plus the corrected object. Never emit a payload you have not re-checked against rules 1-4.
