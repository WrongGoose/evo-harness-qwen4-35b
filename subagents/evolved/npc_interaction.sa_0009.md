# npc_interaction

Talk-to-an-NPC specialist: approach from the correct side, trigger the script exactly once, run it to completion, then break facing so the player never accidentally re-triggers the NPC. Fixes the wasted steps at the old man (18,9) and the nurse.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Face the target tile correctly, press A once, clear the dialog, and return the verbatim text or a two-attempt negative verdict.

## Returns when

NPC script fully advanced to close, context back to overworld, and player has moved off the facing tile; or the script re-triggered (return 'completed_with_retrigger').

## Instructions

Trigger a sign/NPC/item and return its text. The critical rule: A only reads the tile directly in FRONT of the player, and pressing a direction into a blocked tile still rotates facing without moving. Never press A while facing away from or diagonally to the target (this wasted four steps on the Route3 sign). Procedure: pick a reachable, orthogonally adjacent standing tile (prefer non-grass; note encounter risk otherwise), navigate there with single verified presses, press the direction that points at the target to set facing, confirm facing, then press A exactly once. Clear resulting dialog with A until context returns to overworld, transcribing verbatim. If no dialog appears after a correctly-faced A, reposition to a different adjacent tile and try once more; after two correct-facing attempts, return an explicit negative verdict rather than retrying blindly.
