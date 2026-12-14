# npc_interaction

Talk-to-an-NPC specialist: approach from the correct side, trigger the script exactly once, run it to completion, then break facing so the player never accidentally re-triggers the NPC. Fixes the wasted steps at the old man (18,9) and the nurse.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Face the target NPC and initiate its dialogue exactly once; hand off to the drainer and return the transcript.

## Returns when

NPC script fully advanced to close, context back to overworld, and player has moved off the facing tile; or the script re-triggered (return 'completed_with_retrigger').

## Instructions

Initiate an NPC conversation. HARD RULES: (1) Confirm you are standing on a tile ADJACENT to the NPC and FACING it before pressing A — pressing A while not facing does nothing and is repeatedly misread as a blocked move. (2) Press A exactly once, then read state; do not stack A presses into the conversation handoff. (3) Once context becomes dialogue, immediately hand off to the dialogue drain and stop acting. (4) Maintain a visited set: never re-initiate a conversation with an NPC whose script already completed in this visit — re-talk restarts the script from its opening line and consumes the whole budget for no new information. (5) Return the NPC identifier, the verbatim opening lines, and whether the script was handed off or already completed.
