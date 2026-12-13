# delegation_precheck

One-step validator run BEFORE execute_custom_subagent. Confirms every skill_id referenced in the subagent brief actually exists, budgets turns against a measured per-encounter/per-tile cost, sets abort criteria, and forbids the subagent from calling unverified IDs. Directly addresses the 60-turn subagent that produced one battle and the 30-turn subagent that produced zero progress.

- kind: one_step, at most 5 turns
- tools: process_skill, run_skill, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Validate that a proposed skill/subagent id is verified-callable before use; on failure, downgrade to manual control and log the dead id rather than retrying.

## Returns when

Return the corrected brief (or a statement that the task is not worth delegating at the current turn cost) within 5 turns.

## Instructions

Before any delegated action, validate the target identifier against the ACTUAL runtime surface. Rules: (1) For run_skill, the id must have been confirmed callable earlier in this run; ids such as 'battle_turn', 'move_to2', and 'bfs_walk' have all returned 'Skill not found' even when process_skill returned a definition for them — a definition in the skill store does NOT imply runtime callability. (2) For registry subagents (sa_XXXX / named entries), invoke via execute_custom_subagent, never run_skill. (3) On ANY 'not found' or 'failed_to_parse_response' error, do NOT retry the same id and do NOT guess a variant; immediately downgrade to manual press_buttons or get_map_data-driven planning and record the dead id in memory so it is never attempted again. (4) Maintain and consult a 'harness/capability_manifest' memory entry listing verified callable ids; if it does not exist, produce it first. (5) Never let pre-checking consume more than 2 steps.
