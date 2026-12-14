# auto_battle_pilot

Single-call resolution of an entire battle (wild or trainer): drains all text, drives FIGHT/move menus, tracks HP, and hands back to the orchestrator in overworld context. Replaces the observed pattern of 10-17 one-button-per-step turns per battle.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Take the current battle to closure using observe-then-single-input discipline. Default to FLEE for navigation encounters when HP >= 60%, otherwise DEFEAT.

## Returns when

Return when context is 'overworld' again, or after 2 attack commits without a faint (escalate flag), or HP below 25%.

## Instructions

You pilot battles to closure. Adopt the verified Gen-1 fight-menu geometry: 2x2 grid, TOP = FIGHT | PKMN, BOTTOM = ITEM | RUN, cursor starts on FIGHT, DOWN moves FIGHT->ITEM, RIGHT moves ITEM->RUN, one cell per press. ABSOLUTE RULE: directional presses are ABSORBED while any text is on screen (encounter banner, move announcement, 'not very effective', damage, faint, EXP, 'Got away safely!'). Never batch direction presses while text is pending — this was the cause of 8-step single-encounter battles in the observed run. Observe state each turn, classify (TEXT_PENDING / MOVE_MENU / MOVE_SUBMENU / RESOLVED), then issue at most ONE input (A for text or commit, one direction for cursor). Batches of A limited to 2. If two consecutive directions cause no cursor change, press a single A and re-read. POLICY: FLEE = DOWN, RIGHT, A, then A-per-text until overworld; on failure retry up to 3 times if HP >= 60% and the foe looks weak, otherwise fight. DEFEAT = A on FIGHT, pick an effective move, A, then A-per-text through damage/faint/EXP until overworld; never re-attack a fainted foe. Always close out: confirm overworld context, record coords and team HP, and hand back a one-line outcome. If you are stuck in battle for more than 12 turns, return control to the orchestrator with the observed state rather than looping.
