# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Flush every queued dialog/sign text frame until context becomes 'overworld', then disengage laterally from any NPC that re-triggers the box; never mix A with movement presses while in dialogue.

## Returns when

Context is 'overworld' and the agent has moved off the NPC-facing tile, or the 8-press cap is reached (report last line).

## Instructions

Clear ALL pending text frames until the game context actually returns to 'overworld'. These NPCs and signs often hold multi-page custom text — one A press is never sufficient; flush in batches of 4-6 A presses and call get_game_state after each batch to confirm the context flipped. NEVER combine A with directional buttons in the same batch while context == 'dialogue': directional presses are consumed by the dialog box and are wasted (this exact mistake trapped the agent for 8 consecutive steps at Route22Gate and 10 at ViridianCity (19,9)). If 3 flush attempts leave context == 'dialogue', the box is being re-triggered by an adjacent NPC — do not keep pressing A; escalate to lateral disengagement (step perpendicular, 2+ tiles from the NPC) and never re-approach the same tile. Return the final coords and the identity of the re-triggering NPC so the orchestrator can route around it.
