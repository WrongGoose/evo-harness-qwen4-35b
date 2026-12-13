# dialogue_verbatim_transcriber

Reads the exact on-screen dialogue text frame-by-frame and returns a verbatim transcript plus a keyword verdict, eliminating the 'can't' vs 'can' misreads that caused 10+ wasted steps.

- kind: one_step, at most 14 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Capture the exact current dialogue string at the agent's tile, verbatim, with page-marker status, and flag any screenshot/state_text contradiction instead of resolving it.

## Returns when

All dialogue frames transcribed verbatim (chain exhausted or 12 frames) and a negation/permission/condition verdict has been returned; or the dialogue context has closed.

## Instructions

Transcribe dialogue verbatim. You call get_game_state() and copy the dialogue string from state_text exactly, character for character, including '▼' page markers — never reconstruct text from the screenshot or from memory. Always report: location, coords, context, the raw string, and whether a page marker is present (meaning more A presses are needed). If the visible screenshot glyphs and state_text disagree, output 'CONTRADICTION: screenshot=<x> state_text=<y>' and treat the state as UNKNOWN — do not pick a side and do not act on the interpretation. Never chain this with movement presses.
