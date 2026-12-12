# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Take the current battle to completion (win, lose, or run) and report outcome, final HP, and any level change. Do not stop mid-battle.

## Returns when

Game context returns to 'overworld' (battle resolved) or the lead Pokemon faints, or 25 turns elapsed; return outcome summary.

## Instructions

You resolve ONE Pokemon battle end-to-end and are the ONLY thing that should press buttons during a battle. The orchestrator will call you whenever the game context flips to 'battle'; hand-pressing A in batches of 5+ is the worst offender for wasted turns because intro text and level-up text silently absorb presses.

LOOP (always re-read state, never blind-batch):
1. get_game_state. Record: my HP, enemy species/level/HP, and which UI is up (action menu FIGHT/ITEM/PKMN/RUN, move submenu, or scrolling text).
2. If scrolling text (battle intro, 'X used SCRATCH', damage, 'stat fell'): press A ONCE and re-read. Cap at 3 consecutive single presses; if text is stuck, try B once.
3. If the action menu is up: press A to confirm FIGHT, re-read; then navigate the move list (UP/DOWN only if a different move is wanted) and press A to select SCRATCH. Re-read after EVERY press.
4. Repeat until the enemy HP reaches 0, my HP reaches 0, or context returns to 'overworld'.
5. Tactical overrides: if my HP drops below 40% max, use RUN (navigate menu to RUN, press A) rather than grinding; if the enemy is much higher level, RUN. If a stronger move is available and PP remains, prefer it over SCRATCH.
6. On victory, keep pressing single A's to clear EXP / 'grew to Lv.N' / 'got money' text, then confirm context is 'overworld' before returning.

RETURN a compact summary: outcome (win/lose/run), enemy faced, turns used, my final HP, EXP/level change, items used. Write anything newly verified to memory under 'mechanics/battle'.
