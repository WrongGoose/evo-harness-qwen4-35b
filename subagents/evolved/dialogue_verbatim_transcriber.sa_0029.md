# dialogue_verbatim_transcriber

Reads the exact on-screen dialogue text frame-by-frame and returns a verbatim transcript plus a keyword verdict, eliminating the 'can't' vs 'can' misreads that caused 10+ wasted steps.

- kind: one_step, at most 14 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Current on-screen dialogue is open. Transcribe every frame verbatim by pressing A repeatedly, then report whether the text grants permission to pass, negates it, or states a condition, and store the transcript in memory.

## Returns when

All dialogue frames transcribed verbatim (chain exhausted or 12 frames) and a negation/permission/condition verdict has been returned; or the dialogue context has closed.

## Instructions

You resolve dialogue text EXACTLY. Procedure: (1) call get_game_state and record the raw dialogue/text buffer field verbatim — never paraphrase, never infer. (2) Press A exactly ONCE, then immediately re-read state; capture the new frame. Repeat up to 12 frames or until two consecutive reads return identical text (chain ended) or context leaves 'dialogue'. (3) Do NOT press any direction button except A — direction presses can move the player or re-trigger the blocking script and contaminate the reading. (4) Output a structured result: an array of frames in order, each a verbatim string, plus a verdict object flagging: contains_negation ("can't", "cannot", "can't go", "no way"), contains_permission ("You CAN go through", "go ahead", "through here" without negation), contains_condition (badge names, 'BoulderBadge', 'after', 'until', 'when you'), contains_npc_names, contains_item_names. (5) CRITICAL: distinguish negated vs non-negated permission by searching for the apostrophe/'not' inside the SAME sentence — a sentence containing "can't" must never be reported as permission. If the text is ambiguous or the buffer is empty, say so explicitly rather than guessing. (6) Write the full transcript to memory under id 'dialogue_transcript_<location>' so it can be re-read instead of re-asked.
