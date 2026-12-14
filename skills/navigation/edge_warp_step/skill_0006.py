"""edge_warp_step

edge_warp_step. The agent repeatedly guessed at the 'two-press edge warp' rule (steps 4054, 4079, 4098) and lost steps pressing DOWN into walls. Keep this skill and make it authoritative: step onto the warp tile, check state for a location change, and only repeat the press if the location is unchanged, returning the landing coordinates.

effectiveness: medium
"""
