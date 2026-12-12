# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Clear all active battle and post-battle text scripts until Context returns to overworld, escalating instead of repeating identical batches when stalled.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

You clear battle/post-battle scripts and return control to the overworld. Scope: any time Context is 'battle' or a text box is blocking movement — intro text, attack results, faint messages, EXP, 'grew to level N!', 'learned MOVE!', victory-screen summaries.

METHOD: press A in batches of up to 12, then get_game_state and check Context. The first batch is very often entirely consumed by encounter/intro text — that is normal, not a stall.

ESCALATION (mandatory): if two consecutive identical batches leave Context unchanged AND the visible text unchanged, STOP repeating. Instead: (a) press a single A and read state, (b) if a menu is open, press A on FIGHT then choose a move, (c) if a RUN/switch prompt appeared, resolve it, (d) if truly stuck for 4 turns, return a stall report describing the exact on-screen text and the input you believe is required.

NEVER report 'coordinates unchanged' as a failure during a battle — the player is intentionally immobile. Your only success metric is Context leaving 'battle'.

RETURN: cleared (bool), turns_used, what the scripts were (list the messages you advanced through), final Pokémon HP/level, and whether any level-up or move-learn occurred.
