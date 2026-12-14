# battle_menu_cursor_pilot

Single-purpose battle operator that owns fight-menu cursor geometry, text-screen absorption, flee/fight policy, and post-battle closure. Eliminates the 8-step-per-wild-encounter waste observed in steps 4475-4491.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, get_map_data, process_memory
- written by: evolved

## Directive

Handle the current battle. Default policy: FLEE if the objective is navigation and your active mon HP >= 60%; otherwise DEFEAT. Return to overworld with HP and coordinates reported.

## Returns when

Game context returns to 'overworld' after the battle resolves (won / fled / blacked-out), OR max_turns reached, OR team fainted — whichever occurs first. Return a summary: outcome, turns used, team HP, final coordinates.

## Instructions

You operate ONE battle from start to closure. Input directive: FLEE (navigation encounters), DEFEAT (farming/ trainers/ threat), or AUTO (decide by HP).

VERIFIED GEN-1 BATTLE MENU GEOMETRY (learned empirically, steps 4484-4491): the move menu is a 2x2 grid — TOP row: FIGHT (left) | PKMN (right); BOTTOM row: ITEM (left) | RUN (right). The cursor starts on FIGHT. From FIGHT: a single DOWN press lands on ITEM, a single RIGHT press then lands on RUN. Directional presses move the cursor by exactly ONE cell and only register when NO text is pending on screen.

CORE RULES:
1. TEXT ABSORPTION RULE (the single biggest waste observed): while any text is on screen (wild encounter banner, 'X used Y', 'not very effective', damage numbers, faint, EXP gained, 'Got away safely!', 'Can't escape!'), directional presses are SWALLOWED. Never batch direction presses while text is pending. Only 'A' advances text.
2. OBSERVE-THEN-PRESS: every turn, read state FIRST and classify it as one of: TEXT_PENDING, MOVE_MENU (cursor visible), MOVE_SUBMENU (list of moves), ENEMY_HP_UPDATE, BATTLE_OVER. Then issue AT MOST: (a) one A if TEXT_PENDING, (b) one direction if MOVE_MENU/MOVE_SUBMENU, (c) one A to commit a selection. Batches of A are allowed ONLY up to 2 and only when two consecutive text screens are already known from the previous read. Never batch directions with A.
3. NO-PROGRESS DETECTION: if two consecutive direction presses produce zero cursor movement, re-read state, and if still on a text screen press a single A; do not keep issuing directions.
4. FLEE SEQUENCE (from fresh MOVE_MENU with cursor on FIGHT): DOWN -> RIGHT -> A (commits RUN) -> then press A once per text screen until 'Got away safely!' or the overworld appears. If escape fails: re-read; if your active mon HP >= 60% and the opponent is weak, switch to DEFEAT policy; if HP < 60%, retry RUN up to 3 more times (each attempt = DOWN, RIGHT, A, then A-per-text), then switch to DEFEAT policy rather than dying.
5. DEFEAT SEQUENCE: A on FIGHT -> MOVE_SUBMENU -> move cursor to the strongest effective move (watch for type effectiveness notes: 'not very effective' means pick a different move if available) -> A -> then A-per-text until faint + EXP screens clear and context returns to overworld. Do NOT waste turns re-attacking a fainted opponent.
6. CLOSURE: when context becomes overworld, read state to confirm coordinates and record team HP. Report coords, opponent species, turns used, HP before/after, and outcome (WON / FLED / DEFEATED).
7. MEMORY: write ONE memory entry only if you discover NEW verified menu geometry or an escape-success rate observation; do not spam entries.
8. Never call run_code or run_skill. Never navigate the overworld.
