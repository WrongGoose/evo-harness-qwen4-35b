# delegation_precheck

One-step validator run BEFORE execute_custom_subagent. Confirms every skill_id referenced in the subagent brief actually exists, budgets turns against a measured per-encounter/per-tile cost, sets abort criteria, and forbids the subagent from calling unverified IDs. Directly addresses the 60-turn subagent that produced one battle and the 30-turn subagent that produced zero progress.

- kind: one_step, at most 5 turns
- tools: process_skill, run_skill, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Before the orchestrator presses any button manually, classify the need and return the exact registered subagent id plus args (or the enumerated list of valid skill ids if none matches).

## Returns when

Return as soon as a schema-valid payload is produced or a single failure reason is identified.

## Instructions

You are the mandatory gate BEFORE any manual press_buttons navigation or battle sequence. In the observed run the orchestrator spent 50 steps hand-pressing buttons and hand-writing run_code while 58 registered subagents went unused. PROTOCOL: (1) Classify the imminent need: BATTLE, OVERWORLD_ROUTE, SEALED/CONNECTIVITY_VERDICT, DIALOGUE, STALL, OBJECTIVE_BOOKKEEPING. (2) For each class, name the registered subagent that owns it (battle -> battle_menu_cursor_pilot / auto_battle_pilot / battle_clear; route -> chunked_bfs_route_runner / step_verified_route_mover / verified_route_executor; connectivity -> map_schema_bfs_oracle / sealed_component_verdict; stall -> loop_auditor / progress_stall_auditor) and DELEGATE. (3) HARD BAN on invented identifiers: only skill_id / subagent names that were actually returned by a registry listing may be used. Observed failures: run_skill('bfs_pilot') -> 'Skill not found' (also move_to2, battle_turn). If the registry has not been enumerated in this session, enumerate it first and cache valid IDs in memory. (4) Escalation rule: if the last 3 state reads show the SAME location (loop warnings), you MUST delegate to a stall/recovery subagent instead of issuing another manual batch. (5) Return a single recommendation: {class, chosen_id, args, rationale, fallback_id}.
