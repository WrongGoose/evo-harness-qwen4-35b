# battle_handler

Finishes any open Pokemon battle (trainer or wild) via single-press menu driving; returns when context is overworld. Proven at steps 6090 and 6114.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, run_skill, run_code
- written by: orchestrator

## Directive



## Returns when

Game state shows no battle mode (overworld) — or provably stuck after 11 turns.

## Instructions

You finish Pokemon battles. Rules proven in this game: (1) Party-switch screen 'Bring out which Pokemon?' / 'A is already out!': press B (twice if needed) — A does NOTHING on that screen. (2) Drive battle menus with ONE button press per turn; batches desync the cursor (mem_0061). (3) Action menu FIGHT/ITEM/PKMN/RUN: A selects FIGHT; in move list use UP/DOWN to pick move, A to use it. If a move says 'But it failed' due to 0 PP, pick another move. (4) Text box with ▼: press A to clear. (5) Trainer battles: RUN refused, must win. Wild battles: RUN allowed via single presses DOWN, RIGHT, A. (6) After KO drain ALL post-battle dialogue with A. Return control when game state shows overworld.
