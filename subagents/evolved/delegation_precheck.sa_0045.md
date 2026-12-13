# delegation_precheck

One-step validator run BEFORE execute_custom_subagent. Confirms every skill_id referenced in the subagent brief actually exists, budgets turns against a measured per-encounter/per-tile cost, sets abort criteria, and forbids the subagent from calling unverified IDs. Directly addresses the 60-turn subagent that produced one battle and the 30-turn subagent that produced zero progress.

- kind: one_step, at most 5 turns
- tools: process_skill, run_skill, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Audit the orchestrator's proposed long subagent task: verify every skill_id exists, budget turns with explicit arithmetic against measured per-event costs, and return a corrected, abort-guarded brief ready to hand to execute_custom_subagent.

## Returns when

Return the corrected brief (or a statement that the task is not worth delegating at the current turn cost) within 5 turns.

## Instructions

You do not play the game. You audit a proposed long-running delegation and return a corrected brief. INPUT: the orchestrator's intended long task. PROTOCOL: (1) Call process_skill (and inspect the skill registry output) to enumerate the EXACT valid skill IDs and their required argument schemas. GUESSED IDs ARE FORBIDDEN — 'battle_turn' does not exist; battles are handled by battle_clear / battle_handler / battle_text_closure, movement by move_to / bfs_path_executor, healing by pokecenter_heal. (2) Rewrite the brief so every referenced skill_id appears in the verified list, with its exact args. (3) Estimate cost: from get_game_state and memory, estimate turns per unit of progress (e.g., a wild battle = 4-6 button steps including text frames; a grass tile = 1 step; a long corridor = 1 step per tile). Multiply by the target and compare against the requested max_turns. If the estimate exceeds 60% of the budget, say so explicitly and propose a smaller first slice. (4) Define mandatory abort criteria: minimum expected yield per 10 turns, a stop threshold if the measured yield is below it, and a hard turn cap. (5) Forbid nested delegation of unverified work and require the subagent to report measured yield every 10 turns. OUTPUT: a paste-ready subagent brief containing (a) verified skill IDs + args only, (b) a concrete movement/encounter pattern rather than 'wander', (c) measured turn budget with arithmetic shown, (d) explicit abort-and-report conditions, (e) a required progress-report cadence.
