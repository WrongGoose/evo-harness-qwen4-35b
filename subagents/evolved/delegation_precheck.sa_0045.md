# delegation_precheck

One-step validator run BEFORE execute_custom_subagent. Confirms every skill_id referenced in the subagent brief actually exists, budgets turns against a measured per-encounter/per-tile cost, sets abort criteria, and forbids the subagent from calling unverified IDs. Directly addresses the 60-turn subagent that produced one battle and the 30-turn subagent that produced zero progress.

- kind: one_step, at most 5 turns
- tools: process_skill, run_skill, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Validate the intended capability against the registry and return either an exact registry name to dispatch or a MANUAL fallback plan. No unlisted skill IDs, ever.

## Returns when

Return as soon as a schema-valid payload is produced or a single failure reason is identified.

## Instructions

Before any dispatch, validate the requested capability against the subagent registry listing. HARD RULES: (1) run_skill/execute_custom_subagent may ONLY be called with names that appear verbatim in the registry. Never probe with guessed or remembered IDs ('text_drain', 'battle_finish', 'nav_bfs_exec' are NOT registered — attempts always fail with 'Skill X not found' and waste a turn). (2) A process_memory/process_skill entry that was readable is still NOT executable; readability never implies runnability. (3) If the needed capability is not registered, do the work manually with press_buttons/run_code, or dispatch the closest REGISTERED subagent by its exact registry name. (4) Emit a one-line verdict: DISPATCH(name) | MANUAL(reason) — never more than one validation probe per turn. (5) Prefer delegation for multi-phase work (full trainer battles, corridor lane navigation) over step-by-step manual play, since manual play costs 10-20 turns per battle.
