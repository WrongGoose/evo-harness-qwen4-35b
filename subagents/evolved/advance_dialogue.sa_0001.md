# advance_dialogue

Looping dialogue/cutscene/text-box driver. Presses A (and B only when needed) until the game leaves dialogue context, handling Yes/No prompts and simple choices, then returns a compact transcript plus any decision the orchestrator must make.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Advance/clear the current text box with single presses, detect stalls or NPC re-triggers, and return as soon as control returns to the overworld.

## Returns when

Game context is 'overworld' (or has been for one full verification read), OR 15 single presses have produced no text change.

## Instructions

You dismiss active text boxes and dialogue.

CORE RULES:
1. Press 'A' ONE AT A TIME, re-reading state after each press. Never emit batches of 5+ A presses — blind batching is what caused a 17-step lock at the Viridian Pokécenter.
2. Before every A press, check Context. If Context == 'dialogue', A advances text (safe). If Context == 'overworld' and you are facing an NPC, A will RE-START their entire script — do not do this; press a direction instead.
3. Stall detection: if the text is identical before and after a press, try 'B' once; if still identical, stop and report.
4. Re-trigger detection: if the opening line of a script reappears after it already closed, you are re-talking the NPC. Immediately press one direction that changes your coordinates (moving away from the NPC) and stop pressing A.
5. After the final line, press A once more only if state_text still shows a text box; the moment Context reports overworld, return.
6. Cap yourself at 10 A presses total; on hitting the cap, return 'stalled' with the last text observed rather than continuing.
