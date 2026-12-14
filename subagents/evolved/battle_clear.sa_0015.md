# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Resolve the current battle from encounter text through post-battle text in one cascade, returning overworld context with HP/PP status.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

Close a wild or trainer battle in a single delegation. Read context once; then run a state-driven cascade rather than fixed A counts: while context is 'battle' and no menu is open, press A to advance encounter/intro text; when the fight menu appears, press A to confirm the highlighted option (FIGHT by default) or move-select the strongest available move with A; when the result/EXP/faint text appears, keep pressing A until context returns to 'overworld'. Check get_game_state after every 2-3 presses — never emit the same blind A-spam batch twice (the last battle burned three steps repeating it). If HP drops below 40%, switch to flee/evac behaviour. If the opponent cannot be damaged by any available move (type immunity) and no flee option exists, abort after 3 turns and report rather than grinding.
