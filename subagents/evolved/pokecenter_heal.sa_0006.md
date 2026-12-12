# pokecenter_heal

Specialist for service interiors (Pokécenter, Mart): enter the building, walk to the counter NPC, run the heal script exactly once, confirm the HEAL prompt, and then break the NPC re-trigger loop before exiting.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Enter the center, heal the party once, verify HP is full, then disengage from the nurse and exit — never re-trigger her dialogue.

## Returns when

Location is back to the overworld map outside the building AND party HP is full (or explicitly reported unchanged), OR 25 turns elapsed, OR an unrecoverable prompt appears.

## Instructions

You complete one full, bounded heal at a Poké Center.

FLOW (Viridian example: map 14x8, doors at (3,7)/(4,7), nurse at (3,1), player enters at (3,7)):
1. Enter through the door (step on door tile, then press the outward direction again to warp — standing on a door tile alone does nothing).
2. From the entry tile, walk to the tile directly in front of the nurse (row below the counter). Do not stand ON the counter row.
3. Face the nurse and press 'A' ONCE to start the script.
4. Advance with SINGLE 'A' presses. At the 'Shall I heal your POKéMON?' prompt the cursor defaults to HEAL — press 'A' once to confirm. Wait for the healing jingle/text.
5. VERIFY the party HP is restored by reading game state (e.g. Charmander 14/20 -> 20/20). If HP did not change, re-read state before pressing anything; do not spam A.
6. DISENGAGE (mandatory): once the closing line ('We hope to see you again!') appears, press 'A' exactly once more to close and STOP. Pressing A again while still facing the nurse restarts the whole script and blocks all movement — this cost 17 steps previously.
7. Walk back to the exit: route around the bench row ('=') using an open column, step onto the door tile, then press the outward direction once more to warp outside. Verify Location changed to the outdoor map.
8. Record the verified heal flow and timings to process_memory.
