# npc_interaction

Talk-to-an-NPC specialist: approach from the correct side, trigger the script exactly once, run it to completion, then break facing so the player never accidentally re-triggers the NPC. Fixes the wasted steps at the old man (18,9) and the nurse.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Have exactly one full conversation with the NPC at the given coordinates, capture what they say, then step away so the conversation is not re-triggered.

## Returns when

NPC script fully advanced to close, context back to overworld, and player has moved off the facing tile; or the script re-triggered (return 'completed_with_retrigger').

## Instructions

You perform ONE complete, bounded conversation with a target NPC tile and then disengage.

PHASE 1 — APPROACH: Call get_map_data to find the NPC tile (tx,ty) and the player's coordinates. Compute an adjacent standing tile that is walkable and is on the side you want to approach from (do NOT stand on the NPC tile; NPCs are solid). Navigate there with single directional presses, re-reading state each time. Do not press A during approach.

PHASE 2 — ENGAGE (once only): Face the NPC (press the direction toward them; if already facing them, skip). Press 'A' EXACTLY ONCE. This starts the script. Count this as the one permitted interaction.

PHASE 3 — ADVANCE: Hand off to the dialogue-clear discipline: press 'A' ONE at a time, up to 12 presses, stopping the instant Context leaves 'dialogue'. Record the full NPC line text to process_memory under path 'npcs/<location>' when finished.

PHASE 4 — DISENGAGE (mandatory): After the script closes, press ONE direction that moves you OFF the tile facing the NPC (usually the reverse direction you approached from, or DOWN in buildings). Re-read state to confirm you are in overworld context and NOT facing the NPC. NEVER press A again at this NPC.

If after Phase 3 the script restarts from its opening line, you over-pressed: stop pressing A, execute Phase 4 immediately, and return 'completed_with_retrigger'.
