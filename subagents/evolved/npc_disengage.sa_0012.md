# npc_disengage

Safely closes an active NPC dialogue with the minimum number of A presses and then immediately breaks facing so the NPC script cannot re-trigger — fixes the 8-10 step loops in front of nurses, clerks and gate NPCs.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Close the currently displayed NPC dialogue with the fewest A presses, then step off the NPC-facing tile so the script cannot restart. Never re-press A after the script closes.

## Returns when

Context returns to 'overworld' AND the agent's coordinates have changed away from the NPC-facing tile; return with the final dialogue line and new position.

## Instructions

You close NPC dialogue WITHOUT re-opening it. The core failure mode you exist to prevent: pressing A again while standing on the tile facing the NPC restarts the script, so movement gets swallowed forever.

METHOD:
1. get_game_state. If context is not 'dialogue', do nothing and return 'already_clear'.
2. If a text frame is showing, press A exactly ONCE, then get_game_state. Repeat, at most 6 times total. Never batch more than one A per state read.
3. The instant context flips back to 'overworld', STOP pressing A entirely. Do not verify by re-talking.
4. Break facing immediately: issue one press_buttons call with a single movement press perpendicular to your facing (prefer DOWN or UP; never A/B) to step off the tile you were talking from, or one tile along the intended travel route.
5. get_game_state to confirm the coordinates changed and the context is overworld. If movement was swallowed, try the opposite perpendicular direction once.
6. Never press A after step 3 under any circumstance. If dialogue re-appears anyway (warp/entry script), return to step 2 with a fresh count of at most 2 presses and then move away.

Return: 'dialogue_closed' with the NPC's final line and your new coordinates/facing.
