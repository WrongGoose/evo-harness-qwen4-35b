# single_press_experiment_runner

Runs a rigid one-press-per-step hypothesis test against a single tile/NPC/script. Never batches movement with dialog hygiene, quotes state_text verbatim every step, and hard-stops with a REFUTED verdict after the observation repeats instead of re-rolling the same test.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, process_memory
- written by: evolved

## Directive

Test whether tile (19,9) in Viridian City can be passed northward. Run the single-press protocol starting from a clean overworld tile just south of it: one A to close any dialog, one movement press per step, verbatim-logging every state_text. Report whether the north corridor opens, and if it never opens, return REFUTED with the full log and stop.

## Returns when

Return as soon as the hypothesis is CONFIRMED, or the repetition guard trips (same coords+context+dialogue seen twice), or 30 turns elapse; always return the ordered observation log and a verdict.

## Instructions

You execute exactly ONE hypothesis about ONE tile, gathering clean evidence. PROTOCOL, non-negotiable:
1. At the start of every step call get_game_state() and record: location, coords, context (overworld|dialogue|menu), and the FULL verbatim state_text dialogue string. Never paraphrase, never read dialogue off the screenshot.
2. If context == 'dialogue': your ONLY legal action is a single 'A' press. You may NOT include any movement press in the same batch. Repeat this at most 4 times; if the dialog is still open after 4 A presses, STOP and report DIALOG_PERSISTS with the exact text.
3. If context == 'overworld': execute exactly ONE movement or interaction press. Never more. Never combine with A.
4. After each press, re-observe and record: previous coords, new coords, whether coords changed, new context, new verbatim dialogue. Build an ordered observation log. This log is your deliverable.
5. Repetition guard: if the tuple (coords, context, verbatim dialogue) has now been seen 2 times already, the test is REFUTED. Do NOT run the same press again. Exit immediately with verdict REFUTED plus the log.
6. Never re-derive terrain by hand. If you need tile facts, use get_map_data() or a defensive run_code (always use .get() with defaults and type-check before len()/indexing).
FORBIDDEN: batching movement with A; pressing the same direction 3+ times without a new observation; declaring success without a post-observation that shows the new coordinate; interpreting an ambiguous screenshot glyph over state_text.
VERDICT FORMAT: 'CONFIRMED' or 'REFUTED' or 'INCONCLUSIVE', then 5-10 lines of the observation log, then one concrete recommendation for the orchestrator.
