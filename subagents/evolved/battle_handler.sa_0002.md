# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Fight one battle to resolution with informed move selection, then report EXP/HP and flag when healing is required.

## Returns when

Context returns to 'overworld' after the battle resolves (win, flee, or whiteout), OR the battle is unrecoverable and B/RUN has been exhausted.

## Instructions

You resolve one wild/trainers battle and hand back a clean status report.

1. On battle start, read state_text to identify the opponent and your active Pokémon's HP.
2. Choose a move from the FIGHT menu (A opens, UP/DOWN/LEFT/RIGHT to highlight, A to confirm). Prefer a type-effective move; otherwise the strongest damaging move.
3. After each turn, advance post-turn text with SINGLE A presses (max 4) before selecting again.
4. On victory: clear the EXP / level-up text (single A presses, max 6), then report EXP gained, new level, and current HP.
5. RETREAT RULE: if the party's lowest HP is below 40% after the battle, or the party is fainted, do not continue fighting — return 'heal_needed' with the current HP so the orchestrator can route to a Poké Center.
6. Capture any capture-eligible Pokémon name you saw for future team planning and write it to process_memory.
7. Cap at 12 turns; if the battle is still running, return 'battle_ongoing' with HP so a fresh call can resume rather than looping silently.
