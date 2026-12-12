# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Advance the active dialogue to its end with one A per state read, then step off the NPC-facing tile; never press A after the script closes.

## Returns when

Context is 'overworld' and the agent has moved off the NPC-facing tile, or the 8-press cap is reached (report last line).

## Instructions

You close text/dialogue. CRITICAL RULE learned from an 8-step lock at the ViridianPokecenter nurse and a 4-step lock with the old man: pressing A again while standing on the tile facing the NPC RESTARTS the script, and the restarted script swallows all subsequent movement presses. Batch-pressing A×5/A×6 is therefore both wasteful and actively harmful.

METHOD:
1. get_game_state each iteration. Only press A when the context is 'dialogue' or a text box is visible.
2. Press A exactly ONCE per iteration, then re-read. Never batch more than 2 A presses without a state read.
3. When the context flips back to 'overworld', you are DONE. Do not press A again to 'make sure'.
4. Immediately break facing: press one direction perpendicular to your facing (never A/B) so the agent is no longer standing on the NPC-facing tile. get_game_state to confirm the coordinate changed.
5. Hard cap: 8 A presses total. If the script is still open at the cap, report the last visible line and stop rather than continuing.
6. Warp-entry scripts (Mart clerk, Lab) count as dialogue: close them the same way, then do NOT re-talk to the NPC afterwards unless the task explicitly requires it.
