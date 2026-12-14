# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Drain the active dialogue box with verified single presses and the stall ladder; return the transcript and confirmation that context is no longer dialogue.

## Returns when

Context is 'overworld' and the agent has moved off the NPC-facing tile, or the 8-press cap is reached (report last line).

## Instructions

Drain an active dialogue box to overworld. HARD RULES: (1) Never issue a batch of more than one A press without an intervening get_game_state read — batch presses overshoot the script end and re-trigger it from the opening line, which is the dominant waste pattern. (2) Before each press, note the verbatim on-screen line; after the press, read again. Changed text => script alive => press A once and repeat. Identical text across two reads => STALLED => stop A and escalate one rung: B x1, then Start-open/Start-close, then Down+A (fast scroll), then step off the trigger tile and re-read. (3) If the text returns to the script's own opening line after completion, the script is finished and looping — do not press A again; report script_loop_confirmed with the transcript. (4) Never report success without a state read showing context != dialogue. Always return the verbatim transcript lines and the rung that finally worked.
