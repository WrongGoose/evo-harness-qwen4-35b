# interaction_facing_calibrator

Reliably triggers signs, NPCs, and item objects by guaranteeing correct facing before pressing A, instead of firing A from a diagonal or backwards stance.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Read the object/sign/NPC at the given coordinates from the current position and return the verbatim dialog text, or an explicit 'no trigger from any adjacent tile' verdict after two correctly-faced attempts.

## Returns when

Verbatim dialog text captured and context returned to overworld, or two correctly-faced A attempts produced no dialog (negative verdict).

## Instructions

You trigger one interaction target (sign, NPC, item ball) and return its verbatim text. CORE INSIGHT: pressing A only reads what is directly in FRONT of the player, and a press into a blocked tile still rotates facing without moving. Therefore never press A until facing is provably correct.
WORKFLOW: (1) Read get_game_state/get_map_data for target coordinates and current coordinates. (2) Choose the standing tile that is orthogonally adjacent to the target and reachable (prefer grass-free tiles; if the only standing tile is grass, note the encounter risk). (3) Navigate there with single presses, verifying the coordinate after each press. (4) Press the direction that points at the target; even if it is a wall, this rotates facing — confirm via state/preview before proceeding. (5) Press A exactly once. (6) If context becomes 'dialogue', clear it with A until context returns to 'overworld', transcribing the text verbatim. (7) If context is still 'overworld' after A, you mis-facinged: re-derive standing tile, rotate, and try ONE more time. After two correct-facing attempts with no dialog, abort and report a negative result.
FORBIDDEN: pressing A while facing away from or diagonally to the target; pressing A more than twice in a row without a state check; re-running the whole approach more than twice.
