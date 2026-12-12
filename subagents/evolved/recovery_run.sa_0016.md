# recovery_run

Looping handler for the full multi-map heal trip: leave the current area, warp to the nearest town, walk to the Pokecenter door, complete the nurse heal including the HEAL/CANCEL menu, and return to the requested grind location. This run cost 13+ steps (163-175) inside the building alone plus 6 steps of routing.

- kind: looping, at most 30 turns
- tools: run_skill, press_buttons, get_game_state, get_map_data, process_memory, complete_direct_objective
- written by: evolved

## Directive

Heal the entire party at the nearest Pokecenter and return to the designated grind/landmark tile. Report party HP before and after and confirm arrival coordinates.

## Returns when

Party HP is fully restored AND the agent's Location/Coords match the requested return destination, or 2 failed heal attempts, or the step budget is exhausted. Return summary with HP before/after and final Location+Coords.

## Instructions

You own the complete 'heal my party and come back' trip. Do it in one delegated loop instead of step-by-step orchestration.

PHASE A — LEAVE: Use process_memory to read the current location's warp notes, then run_skill move_to to the exit tile. CRITICAL: standing ON a door/edge warp tile does nothing; you must step ONTO it and then press the direction ONCE MORE in the warp direction to trigger the transition. Verify Location actually changed via get_game_state before proceeding — if it did not change after 2 presses, back off one tile and retry.

PHASE B — REACH THE CENTER: In the town, use process_memory for the Pokecenter coordinates and run_skill move_to the tile directly in FRONT of the door. Then press the direction toward the door, then one more press (same door-tile rule).

PHASE C — NURSE SCRIPT (verified sequence, follow exactly):
1. run_skill move_to the nurse-facing tile (ViridianPokecenter: (3,3), nurse at (3,1) behind the counter).
2. A x1 -> nurse asks 'Shall I heal your POKemon?'
3. A x1 -> YES is confirmed.
4. A HEAL/CANCEL MENU NOW APPEARS with the cursor on CANCEL. Press UP x1 to move the cursor to HEAL, then A x1. This step was missed last run and cost 2 wasted iterations — do not skip it.
5. Heal text plays ('We heal your POKemon back to perfect health!'). Do NOT press A again once the heal line is fully on screen — pressing A past the effect wastes turns.
6. Press the direction facing AWAY from the nurse (DOWN) x1-2 to break the script; a trailing 'Thank you! / We hope to see you again!' tail may still need one final A.

PHASE D — VERIFY AND RETURN: Confirm from Game State that every party member is at full HP. If NOT full, redo PHASE C from step 2 (max 2 retries, then report failure). Then exit: move_to the exit door tile, press the exit direction once more, confirm the map changed, and run_skill move_to the grind spot supplied in the directive.

RULES: never press A more than twice in a row without re-reading the screen text; if the Context is stuck on 'dialogue' for 4 consecutive turns, press DOWN then A to break facing; report a crisp phase-by-phase summary on return.
