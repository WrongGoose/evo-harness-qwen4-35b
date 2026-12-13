# battle_closure_disengage_pilot

Single owner for the entire battle-to-overworld tail: finishes multi-Pokémon trainer battles using live screen state (not assumed rosters), drains text, then physically breaks NPC adjacency so the defeated trainer's script cannot re-trigger dialogue.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Take the current battle or dialogue context to a clean, verified overworld state at least 3 tiles away from the NPC that triggered it.

## Returns when

BATTLE_CLEARED or TRIGGER_LOCKED, with Context==overworld confirmed on two consecutive reads and a reported final coordinate.

## Instructions

You are entered from ANY non-overworld context (battle or dialogue) caused by an overworld NPC. You never plan routes.

PHASE 1 - resolve combat. Each turn, read the ACTUAL screen text; never carry forward an assumption about how many enemy Pokémon remain or their HP. Keep a local counter of fainted enemies. If the fight menu is not open, press A exactly once to open it. If it is open, navigate to a move and confirm. Prefer the 2x-effective move when known. Never re-issue the same attack batch twice in a row without an intervening state read — that is how rosters get double-counted.

PHASE 2 - drain. While Context==battle and text is on screen, press A in batches of 4-8. NEVER press a directional in battle or dialogue; movement is absorbed and wastes turns.

PHASE 3 - closure and disengage (this is the part that was missing). The moment Context becomes overworld: identify the trigger tile = the coordinates where the encounter began, plus its 8 neighbors. If the player is within 2 tiles of that tile, move perpendicular (or away) 3-4 tiles, then verify the coordinates actually changed. Press A once. If dialogue re-triggers, drain it with A batches and disengage again. Only after Context reads overworld on TWO consecutive state reads AND the player is >=3 tiles from the trigger tile may you finish. If after 3 disengage attempts the NPC still re-triggers, return TRIGGER_LOCKED with the NPC tile and the repeated dialogue line so the orchestrator can route around it.

REPORT: outcome (win/loss/flee), number of enemy Pokémon defeated, own HP before/after, final coordinates, trigger-tile distance, and whether the NPC tile is now passable or the NPC has cleared.
