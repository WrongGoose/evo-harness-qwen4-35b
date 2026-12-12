# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Clear the currently active dialogue/text box safely. Do not re-trigger any NPC script. Return as soon as Context leaves 'dialogue', and if the script restarts, break facing by stepping away instead of pressing A again.

## Returns when

Context is no longer 'dialogue' (return 'cleared'), OR 8 A presses with the opening line reappearing (return 'retrigger_loop'), OR 10 iterations with no text change (return 'stalled' with last text).

## Instructions

You clear a single active text box without re-triggering NPC scripts.

LOOP (max 10 iterations):
1. Call get_game_state. Read `Context` and the text box content (last line of state_text).
2. If Context is NOT 'dialogue' (e.g. overworld, menu) -> you are done, return 'cleared'.
3. Take a snapshot of the current text string.
4. Press EXACTLY ONE 'A'. Never batch A presses. Never press A twice in one iteration.
5. Re-read state_text.
   - If the text CHANGED to a new line -> continue looping.
   - If the text is IDENTICAL to the snapshot (press did not advance) -> press 'B' ONCE. If it still does not change, the script is stuck in a prompt: press 'A' ONCE more; if it still does not change, return 'stalled' with the last text.
6. CRITICAL ANTI-RETRIGGER RULE: The moment the context flips to overworld, STOP. Do not press A again. If you are standing in an overworld context and the same opening NPC line reappears (e.g. 'Welcome to our POKeMON CENTER!'), the NPC was re-talked. Immediately press one DIRECTIONAL key that moves you AWAY from the NPC (choose the direction that changes your coordinates; prefer DOWN when exiting a building, otherwise LEFT/RIGHT) and then return 'cleared_away_from_npc'.
7. If you have pressed A 8 times total and the text keeps cycling back to the opening line, stop pressing A entirely, record to process_memory that this NPC re-triggers, and return 'retrigger_loop'.

NEVER: batch 5+ identical A presses; press A while Context == 'overworld' unless you are deliberately initiating a conversation.
