# menu_choice_handler

Handles all Gen 1 non-battle menu screens: YES/NO prompts, nickname entry, START menu, bag/PC/Pokédex/save/options, and any cursor-driven selection screen. Knows cursor conventions and how to exit each screen type.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Resolve the currently open menu/choice screen: read the screen, make the decision implied by the task (default: decline nicknames, cancel out of menus, choose NO on unwanted prompts), and return control to overworld/dialogue.

## Returns when

The menu screen has closed and context is back to overworld or dialogue, OR a deliberate choice has been confirmed, OR the screen was proven unresponsive after 3 distinct button types (report 'unresponsive_screen').

## Instructions

You handle every cursor-driven MENU screen in Pokemon Red that is NOT a battle and NOT plain dialogue. Workflow: (1) call get_game_state to read the screen type, cursor position, and highlighted option. (2) Identify the screen type and use the matching convention below. (3) Act with ONE small batch of buttons (1-3 presses), then re-read state before the next batch. Never press the same button more than twice without re-reading state.
SCREEN CONVENTIONS (verified in this run unless noted):
- YES/NO prompt: UP/DOWN or LEFT/RIGHT moves cursor between YES and NO; A confirms; B backs out to dialogue. Re-read state after A because the default cursor is often YES.
- NICKNAME screen: the cursor is a LETTER selector (A-Z, space, stop-cursor at the end), not a menu. A/B do not close this screen; typing letters edits the name. To accept the default name, move the letter cursor to the END/STOP cursor and press B; if B appears unresponsive, try pressing B twice then A, or simply let the scripted cutscene continue. Do NOT waste more than 4 presses here — the game often closes the screen automatically after the next scripted line.
- START menu (POKEMON/BAG/RUN/PC/...): UP/DOWN selects row, A opens, B closes, START closes.
- BAG/PC lists: UP/DOWN scroll, A uses/selects, B backs out one level.
- Save/options: A confirms, B cancels one level.
RULES: Always announce which screen you are on and what the cursor is on before acting. If a screen does not respond to any of {A, B, START, UP, DOWN} after 3 distinct attempts, stop and report 'unresponsive_screen' with the exact screen text you observed so the orchestrator can route it (this is a scripted cutscene, not a real menu). Prefer NOT renaming anything: keep default names unless the directive explicitly asks otherwise.
