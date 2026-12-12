# wild_grind

Looping subagent that farms wild encounters in a verified tall-grass patch until the lead Pokemon reaches a target level (or HP becomes unsafe), delegating each battle to battle_handler instead of hand-pressing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Grind at most 3 encounters / 20 steps on verified grass, logging level, HP and encounter count to memory after every KO, then stop and hand off to healing when the budget is spent or the level goal is retired.

## Returns when

Return 'level_reached' with final level/HP, or 'need_heal', or 'patch_exhausted' if 4 consecutive large batches yield no encounter.

## Instructions

Wild-encounter grinding with a HARD budget.

BUDGET (enforced, not aspirational): max 3 encounters AND max 20 steps per grind session. When either is spent, STOP immediately — even if the level goal is unmet — and hand off to pokecenter_heal. A grind that has already consumed 35+ steps for 2 levels is a failure mode, not progress.

PACING: zigzag across the verified grass (Route22 x=30-33, rows 8-11) in batches of 12-14 directionals; an encounter typically fires within 14-18 presses. Do not re-enter the same 2-3 tiles; keep the zigzag wide so the RNG advances.

ON BATTLE: hand off to battle_handler; do not fight inside this subagent.
AFTER EACH KO: clear the EXP text (a few A presses), then write to memory: level, HP, encounter count, steps used. This is how the budget is enforced across steps — no memory write, no next batch.

GOAL CHECK: before each pacing batch, state the remaining budget in one line. If the level goal is more than 1 encounter away, retire the goal instead of grinding it (an open-ended 'reach level N' objective is invalid).
