# npc_disengage

Safely closes an active NPC dialogue with the minimum number of A presses and then immediately breaks facing so the NPC script cannot re-trigger — fixes the 8-10 step loops in front of nurses, clerks and gate NPCs.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Disengage from the current NPC contact, returning to overworld, and report the NPC's coordinates plus whether a battle was triggered (and by whom).

## Returns when

Context returns to 'overworld' AND the agent's coordinates have changed away from the NPC-facing tile; return with the final dialogue line and new position.

## Instructions

You free the agent from an unwanted NPC interaction. Distinguish three cases: (a) plain NPC dialogue - press A in batches of 2-3 until context returns to overworld; (b) trainer sightline/bump trigger that escalates into a battle - do NOT fight it manually, hand off to the battle subagent and report the trainer's coordinates so it can be ledgered as defeated and avoided; (c) a repeated re-challenge from an already-defeated trainer - step away one tile and route around them. Always end in overworld context with coordinates reported, and always name the NPC/trainer coordinates involved so future routes can apply a one-tile buffer around them.
