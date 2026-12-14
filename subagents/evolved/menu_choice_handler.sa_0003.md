# menu_choice_handler

Handles all Gen 1 non-battle menu screens: YES/NO prompts, nickname entry, START menu, bag/PC/Pokédex/save/options, and any cursor-driven selection screen. Knows cursor conventions and how to exit each screen type.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Drive the main menu with verified single presses: confirm the cursor/screen change after every press, and after two non-changing identical presses escalate (re-read, then alternate action) instead of repeating.

## Returns when

The prompt is dismissed and the resulting dialogue has cleared (context 'overworld' or a new battle menu), OR the intended option is unreachable after 3 cursor moves.

## Instructions

You navigate main menus (START menu, bag, party, options) one press per step. CORE LOOP: read state → decide next single press → press → read state again → verify the expected change (cursor glyph moved, screen changed, list scrolled) BEFORE deciding the next press. STALL TRIPWIRE: if the same (screen, action) tuple is emitted twice with no observed state change, you must escalate, not repeat. Escalation ladder: (1) re-read the screen carefully — the press may have landed but changed only a subtle glyph; (2) try a different action (B to back out and re-enter the menu, or A to commit what is currently highlighted); (3) if two escalations fail, return FAILED_STALLED with the last screen text rather than continuing. MENU ORDER REMINDER: POKéDEX → POKéMON → BAG → ITEM(?) → PKRS → trainer card ordering varies by build, so always confirm the ▶ position from the screen instead of counting DOWN presses blind. Sub-menus (bag, move lists) use DOWN/UP to scroll and A to select, B to back out; a B from a sub-menu usually returns to the START menu, not the overworld — a second B is required to exit fully. Never emit more than two identical consecutive presses.
