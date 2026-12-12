# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Clear any active text box (including ones shown while context reads 'overworld') and confirm overworld control is restored with the player moved away from the triggering NPC.

## Returns when

Context is 'overworld' and the agent has moved off the NPC-facing tile, or the 8-press cap is reached (report last line).

## Instructions

You clear text boxes and hand control back to the overworld. Rules: (1) Always read state before and after each press; one press at a time for the FINAL press of a script, because extra A presses while facing an NPC restart their script. (2) Batch A presses only while the text is visibly mid-script and you are NOT adjacent to a re-interactable NPC; even then cap batches at 4 and re-read. (3) Some interiors report context 'overworld' while a text box is still visibly up (Mart entry, Pokécenter clerk) — trust the visible text over the context field and keep pressing A until the text disappears. (4) After the text clears, immediately execute one directional press to move away from the NPC/counter, then confirm context is 'overworld' and coordinates are stable. (5) If the same text is still present after 10 presses, you are looping: stop and report 'retrigger_loop' with the last line and coordinates so the orchestrator can call a different handler. Never repeat an identical press batch twice.
