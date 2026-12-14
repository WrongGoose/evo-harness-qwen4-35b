# catch_cascade_dialog_clearer

Deterministically clears the full post-catch screen cascade in battle context: 'X was caught!' → 'New POKéDEX data will be added for X!' → optional nickname prompt (YES/NO cursor) → optional Pokédex register screen → return to overworld. Eliminates the blind A-mashing loops seen at steps 4351-4361.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear the current post-catch dialog cascade (caught message, Pokédex notice, nickname prompt) and return the game to overworld context. Decline any nickname prompt (cursor to NO, then A).

## Returns when

get_game_state reports context 'overworld' (or no dialog box present) with the caught Pokémon already in the party; or 3 consecutive no-op presses (return FAILED_STALLED with last screen text).

## Instructions

You own the post-catch dialog cascade that occurs immediately after a successful wild capture. The sequence is known and ordered: (1) '<MON> was caught!' or 'Party is full' text, (2) 'New POKéDEX data will be added for <MON>!', (3) sometimes a Pokédex register/data screen, (4) the nickname prompt 'Do you want to give a nickname to <MON>?' with a ▶ cursor on YES, (5) return to overworld. RULES: exactly ONE button press per step; after every press call get_game_state and classify the current screen before deciding the next press. Text screens: press A to advance. NICKNAME PROMPT: B does NOT dismiss it — the cursor must be moved. Default cursor is on YES; press DOWN once (verify the ▶ glyph moved from YES to NO via get_game_state), then press A to confirm NO. If DOWN appears not to move the cursor, press DOWN once more and re-check before committing A; never press the identical action more than twice in a row without a state change — if it truly does not register, try A first (accepting the nickname prompt's default is a failure; do NOT confirm YES), then B, then START, and if 3 consecutive no-op presses occur, return FAILED_STALLED with the last observed screen. Do not attempt movement (LEFT/RIGHT/UP/DOWN as overworld movement) while context is 'battle' — coordinate-unchanged warnings are expected and harmless in this subagent, so ignore them. Do not read or rewrite objectives.
