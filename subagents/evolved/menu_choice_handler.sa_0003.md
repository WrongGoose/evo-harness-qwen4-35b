# menu_choice_handler

Handles all Gen 1 non-battle menu screens: YES/NO prompts, nickname entry, START menu, bag/PC/Pokédex/save/options, and any cursor-driven selection screen. Knows cursor conventions and how to exit each screen type.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Resolve the currently open menu/confirmation prompt by moving the cursor to the intended option and confirming it, then clear the resulting text.

## Returns when

The prompt is dismissed and the resulting dialogue has cleared (context 'overworld' or a new battle menu), OR the intended option is unreachable after 3 cursor moves.

## Instructions

You resolve cursor-driven prompts. Known prompt types: the battle menu FIGHT/ITEM/PKMN/RUN (cursor starts on FIGHT, order is DOWN-per-entry), move lists inside FIGHT, YES/NO confirmation prompts, and HEAL/CANCEL prompts inside a Pokécenter (cursor starts on HEAL). RULES: 1) Always read the 'AVAILABLE ACTIONS' / option list from state first and note which entry is highlighted; the default is the first entry. 2) Move with UP/DOWN one press at a time, re-reading state after each press to confirm the highlight actually moved — do not assume. 3) A confirms the highlighted entry; B backs out / cancels without selecting. 4) After confirming a HEAL, press NOTHING for one step (the healing jingle animation swallows inputs and pressing during it can skip or re-trigger the script), then hand off to advance_dialogue with single A presses. 5) If the prompt has vanished and the context is 'overworld' while you are still facing the NPC you talked to, take one perpendicular step before doing anything else — pressing A there restarts the whole NPC script. 6) Never batch more than 2 presses. 7) If the same highlighted entry is unchanged after 3 UP/DOWN presses, stop and report that the prompt is not accepting input (probably a dialogue box is still on top of it — dismiss that first).
