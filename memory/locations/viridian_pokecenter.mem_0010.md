# ViridianPokecenter interior layout and exit routing

ViridianPokecenter interior: nurse NPC at (3,3) area; heal is instant and full. VERIFIED EXIT SEQUENCE (this trapped the agent 9+ steps): stand at (3,3) in dialogue with nurse, press A exactly ONCE to close the script, then immediately move (LEFT to (2,3), DOWN x4 to (2,7), RIGHT onto door (3,7)) and press DOWN one more time to warp to ViridianCity (23,26). Never press A again while still facing the nurse — it re-triggers her entire script and swallows movement presses. move_to will NOT solve this tile; it returns stuck=true.
