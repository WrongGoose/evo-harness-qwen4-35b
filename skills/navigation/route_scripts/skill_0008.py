"""viridian_gambler_sequence

Executes the VERIFIED (mem_0015, re-confirmed steps 992-1000) Viridian City north-corridor sequence: from (19,10) area, talk to the girl at (17,9), then the sleeping gambler at (18,9) to get 'You can go through here!', closing each dialog fully with A before moving, then steps onto trigger tile (19,9), clears its dialog, and tests passage to (19,8). Each dialog is closed by polling state rather than blindly batching presses.

effectiveness: medium
"""
