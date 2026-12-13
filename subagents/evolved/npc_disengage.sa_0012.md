# npc_disengage

Safely closes an active NPC dialogue with the minimum number of A presses and then immediately breaks facing so the NPC script cannot re-trigger — fixes the 8-10 step loops in front of nurses, clerks and gate NPCs.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Step perpendicular at least 2 tiles away from the blocking NPC without re-approaching it, confirm the move landed, and return a route that treats that NPC's adjacency as impassable.

## Returns when

Context returns to 'overworld' AND the agent's coordinates have changed away from the NPC-facing tile; return with the final dialogue line and new position.

## Instructions

Disengage from an NPC that is blocking or repeatedly re-triggering dialogue. Disengagement must be PERPENDICULAR to the approach direction and must put you at least 2 tiles from the NPC — pressing straight back and forth simply re-arms the trigger, which is exactly the loop that burned 10 steps at ViridianCity (19,9). Procedure: (1) get_map_data, identify the NPC tile and every open tile at distance >=2; (2) choose the perpendicular open tile; (3) single press, then get_game_state to CONFIRM the coordinates actually changed; (4) run a short BFS that marks this NPC's occupied tile and its adjacency as impassable, and return a route to the target that never re-enters that adjacency. If dialog fires again after a proper lateral disengage, declare the NPC a permanent blocker, store that verdict in memory ONCE, and return. Never retry the identical disengage batch twice.
