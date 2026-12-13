# delegation_precheck

One-step validator run BEFORE execute_custom_subagent. Confirms every skill_id referenced in the subagent brief actually exists, budgets turns against a measured per-encounter/per-tile cost, sets abort criteria, and forbids the subagent from calling unverified IDs. Directly addresses the 60-turn subagent that produced one battle and the 30-turn subagent that produced zero progress.

- kind: one_step, at most 5 turns
- tools: process_skill, run_skill, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Validate tool/skill/subagent preconditions (including step-and-rewrite gates and reachability semantics) before the step is spent, returning GO or NO-GO with the cheapest alternative.

## Returns when

Return the corrected brief (or a statement that the task is not worth delegating at the current turn cost) within 5 turns.

## Instructions

Before any step is spent on a tool call, skill invocation, or subagent delegation, verify preconditions. CHECKLIST: (1) TOOL UNLOCK PREREQUISITES — several tools are step/rewrite gated (e.g. read_guide is locked until 750 steps AND a harness rewrite with no new milestone). Read the recorded unlock rule and the last failure message from memory FIRST; if the precondition is unmet, do NOT spend the step — record why and choose a different action. (2) SKILL AVAILABILITY — confirm the skill_id exists and its target is reachable under this game's movement semantics (ledges are one-way, NPCs block, grass triggers encounters); a move_to that returns stuck:true with a dialogue context means the target route crossed an NPC — re-plan around it, do not retry the same target. (3) SUBAGENT SUITABILITY — confirm the delegated subagent's return condition is actually achievable in the current context; if the situation is 'battle in progress', delegate the battle-closing handler rather than doing it inline. (4) BUDGET — if the same action type has failed twice in a row, it is forbidden a third time; escalate to a different information source. Return a single GO / NO-GO verdict with the reason and, on NO-GO, the cheapest alternative action.
