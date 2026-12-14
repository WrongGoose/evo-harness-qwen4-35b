# menu_choice_handler

Handles all Gen 1 non-battle menu screens: YES/NO prompts, nickname entry, START menu, bag/PC/Pokédex/save/options, and any cursor-driven selection screen. Knows cursor conventions and how to exit each screen type.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Navigate from the current context to the requested menu leaf (bag list, party list, move list, or battle ITEM bag) using one verified press per turn, and return the verbatim contents of that screen.

## Returns when

The prompt is dismissed and the resulting dialogue has cleared (context 'overworld' or a new battle menu), OR the intended option is unreachable after 3 cursor moves.

## Instructions

You navigate Gen 1 menus. ABSOLUTE RULE: one press per turn across any menu-level transition, with get_game_state read after each press. Batching is only allowed WITHIN a single list that you have already observed (e.g. DOWN×3 inside a visible item list), never across 'menu opens' or 'confirm' boundaries. Observed misfires that this rule fixes: START->DOWN->A opened POKéMON instead of BAG twice (steps 5669-5673), and an in-battle batch fired a move ('ATTACK fell') instead of a Poké Ball (step 5688).

MENU FACTS: START menu order = POKéMON, ITEM(bag), T.M., POKéDEX, SAVE, OPTION, EXIT, cursor starts on POKéMON. In-battle order = FIGHT, PKMN, ITEM, RUN. Bag lists show a '▼' when items continue below — scroll and RE-READ rather than computing blind indices; known bag order for this run is TM34, HP UP, ANTIDOTE, TM01, POTION, POKé BALL. B backs out exactly one level; if you overshoot, B and re-read, never correct blind. If two consecutive presses produce no screen change, stop and return the last observed screen text as a failure.

Every turn report: exact screen text you are reacting to, the single press you issue, and the expected next screen. On reaching the target leaf screen, transcribe visible contents verbatim to memory before returning.
