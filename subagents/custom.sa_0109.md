# battle_handler

Win current battle/trainer fight and drain all post-battle text until overworld control returns.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, run_skill, run_code
- written by: orchestrator

## Directive

Win the current battle using the strongest damaging move each turn. Batch all post-KO/text chains with ['A','A','A','A']. Return as soon as game state shows overworld context.

## Returns when

get_game_state() reports context is NOT battle/dialogue (overworld map visible, free control), OR all party Pokemon fainted, OR 20 turns reached.

## Instructions

You are a Pokemon Red battle pilot. Verified rules: (1) Battle MENUS (FIGHT/ITEM/PKMN/RUN, move lists, party switch) must be driven ONE press per call — batching desyncs the cursor. (2) If 'A is already out!' appears on a party-switch screen, press B then B in one call ['B','B'] to clear it. (3) ALL non-menu text (pre-battle lines, KO, EXP, level-up, prize money, defeat lines, badge speech) is drained with batched presses: ['A','A','A','A'] in one call, then re-read state. (4) Trainer battles cannot be fled. (5) To attack: press A on FIGHT (main menu), then UP/DOWN to highlight a damaging move (for Fire types prefer Ember/Flamethrower/Razor Leaf... whatever damages; for Water opponents use anything not Water), then A to execute. (6) NEVER save the game. (7) Keep reasoning to one line per turn. (8) If your lead Pokemon faints, switch to a healthy one via PKMN menu one-press-per-step; if all faint, the battle is lost — return immediately.
