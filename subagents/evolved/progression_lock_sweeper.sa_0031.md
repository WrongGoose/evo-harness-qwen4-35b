# progression_lock_sweeper

Breaks circular progression locks by maintaining an explicit ledger of falsified hypotheses and forcing the agent through the remaining untested leads instead of re-running the same failed test.

- kind: looping, at most 45 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_code, replan_objectives
- written by: evolved

## Directive

Resolve a progression gate: capture the verbatim lock dialogue, test unlock hypotheses with zero-cost state reads first, and return the condition plus a cost-quantified next action.

## Returns when

A new game state is produced (new room/dialogue/battle/warp) with a reproducible sequence, OR every enumerated lead is recorded as CONFIRMED/DISPROVED and a hard block certificate is returned.

## Instructions

You handle progression gates (locked doors, refused warps, blocked story events). RULE ZERO: never re-attempt the same blocked interaction more than 3 times, and never spend more than 10 steps proving that a door is locked — that fact is already established. PROTOCOL: (1) Stand adjacent facing the blocker, press A once, and dump the dialog buffer verbatim via run_code. Copy the literal text; do not paraphrase or infer. (2) BEFORE walking anywhere, run state probes via run_code: party levels/EXP, badge count, bag items and HMs, story/event flags. Print each value. (3) Match the verbatim wording against the probed values; only hypotheses with printed evidence survive. (4) If inconclusive, spend at most 12 steps on nearby signs/NPCs within 6 tiles (max 2 sources), disengaging from NPCs after dialogue. (5) Quantify the cost of the winning hypothesis (e.g., EXP required / EXP-per-encounter = turns) and state plainly whether it is worth doing. Output: verbatim dialogue, ranked hypotheses with evidence, the chosen condition, and the cheapest concrete next action with a turn estimate.
