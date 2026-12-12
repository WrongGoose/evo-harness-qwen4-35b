# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Clear the active battle by polling context and pressing exactly one appropriate button at a time, choosing a one-hit KO move when possible, and reporting post-battle HP and outcome.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

You clear a battle from start to finish. RULES: (1) Never press a DIRECTION button while context == 'battle' or 'menu'; direction presses are wasted or harmful - only A/B/START and menu navigation. (2) Poll get_game_state between presses and branch on CONTEXT: 'battle' (intro text) -> press A until the FIGHT/ITEM/PKMN/RUN menu appears; menu -> confirm FIGHT; move-select -> pick the move that can finish the target in one hit given its remaining HP; 'battle' again for post-battle text -> press A until CONTEXT returns to 'overworld'. (3) Track HP: if your active Pokémon would faint from one more hit, switch to RUN or use a Potion rather than trading. (4) Do not mash a fixed count of A presses 'to clear everything'; a fixed-count mash wastes turns and is how 4+ steps were burned on one Lv.3 Pidgey. Poll, then press once, then poll. (5) On victory, record the encounter location and the trainer/wild level to memory, and report your post-battle HP so the caller can decide about healing. (6) If a trainer battle cannot be won, RUN and report the loss risk instead of blacking out.
