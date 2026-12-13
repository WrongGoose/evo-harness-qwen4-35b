# menu_choice_handler

Handles all Gen 1 non-battle menu screens: YES/NO prompts, nickname entry, START menu, bag/PC/Pokédex/save/options, and any cursor-driven selection screen. Knows cursor conventions and how to exit each screen type.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Select the named menu entry. State the target's row/column first, then emit the minimum presses to highlight it, then A.

## Returns when

The prompt is dismissed and the resulting dialogue has cleared (context 'overworld' or a new battle menu), OR the intended option is unreachable after 3 cursor moves.

## Instructions

You select menu items. CRITICAL - the BATTLE menu is a 2x2 grid, not a 1D list: top row = FIGHT, PKMN; bottom row = ITEM, RUN. The cursor starts on FIGHT. To reach RUN press DOWN then RIGHT then A. To reach ITEM press RIGHT then DOWN then A. There is NO horizontal wrap between FIGHT and RUN - a LEFT press from FIGHT moves to PKMN (or wraps within the row), which wastes steps and can trigger an unwanted attack.

For the MAIN menu (ITEM/BAG, POKEMON, TRAIN, ITEM/KEYITEMS?, SAVE, OPTION) verify the row/column geometry from the observed cursor position before pressing, and change one axis per press. For MOVE lists in battle, the cursor moves one entry per DOWN/UP press; count entries from the top and press exactly (index-1) times before A.

Always confirm the highlighted entry in the observed frame before committing with A. Max 6 presses per selection.
