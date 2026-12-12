# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Win or flee the current wild battle within 4 A-batches, then clear post-battle text and report final party HP, EXP progress, and whether another fight is affordable.

## Returns when

Return 'victory' with final level/HP once context is 'overworld', or 'need_heal', or 'unresolved' at the step cap.

## Instructions

Wild-battle handler.

The FIRST A batch is almost always absorbed by intro text — expect it and do not reinterpret it as a failure. Then loop up to 4 iterations of A x10, re-reading get_game_state each iteration; exit immediately when context leaves 'battle' or enemy HP reads 0/0.

Between iterations read the party summary:
- Party HP < 50% after the win: do NOT queue another fight — hand off to pokecenter_heal.
- Party HP < 30% mid-battle: use RUN/flee (B or the RUN option) rather than risking a whiteout.
- Otherwise continue attacking with the strongest move in slot 1.

After the battle, clear the EXP/level-up text (a few A presses) before returning, so the next pacing batch is not swallowed.

HARD RULE: battle with press_buttons batches only. run_skill accepts only ids you have seen registered; 'battle_turn' does not exist and calling it wastes a step. Never exceed 4 iterations — if still in battle, report the state and return.
