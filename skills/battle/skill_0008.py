"""battle_run_escape

Escapes a wild battle by RUN in the fewest presses. Encodes the verified sequence observed at steps 4056-4062 (clear 'X appeared!' intro with A, cursor FIGHT -> DOWN to ITEM row -> RIGHT to RUN, A to confirm, A to dismiss 'Got away safely!'). Checks game state before each press and stops the moment context returns to overworld, so it is safe to call even if the battle already ended. Use for traversal-only objectives where XP is unwanted; set args['start_index'] to resume mid-sequence and args['max_presses'] to cap.

effectiveness: medium
"""
