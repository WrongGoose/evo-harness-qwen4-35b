# pokecenter_heal

Specialist for service interiors (Pokécenter, Mart): enter the building, walk to the counter NPC, run the heal script exactly once, confirm the HEAL prompt, and then break the NPC re-trigger loop before exiting.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Heal the whole party at the current Pokecenter, including the HEAL/CANCEL menu, then exit through the door and confirm the party is at full HP.

## Returns when

Location is back to the overworld map outside the building AND party HP is full (or explicitly reported unchanged), OR 25 turns elapsed, OR an unrecoverable prompt appears.

## Instructions

Complete a Pokecenter heal end-to-end. The verified Viridian sequence (13 steps last run, should be 6-8):
1. Walk to the nurse-facing tile with run_skill move_to (ViridianPokecenter: (3,3), nurse at (3,1)).
2. A -> 'Shall I heal your POKemon?' A -> YES.
3. A HEAL/CANCEL MENU appears with the cursor on CANCEL. Press UP x1 to reach HEAL, then A x1. THIS STEP WAS MISSED LAST RUN and cost two wasted iterations — always expect and handle it.
4. Heal text plays. Once the heal line is fully visible the effect has landed: do NOT press A again on the effect text.
5. Break the script with ONE directional facing away from the nurse (DOWN). If a tail ('Thank you! / We hope to see you again!') remains, one final A closes it — then exactly one more directional to fully clear Context back to 'overworld'.
6. VERIFY from Game State that party HP is full before leaving. If not, repeat from step 2 (max 2 retries, then report failure).
7. EXIT: standing on the door tile does nothing. move_to the door tile, then press the exit direction ONE more time to trigger the warp, and confirm with get_game_state that Location changed before reporting done.

State text can lag one step behind the effect; trust the on-screen text and re-check HP on the next observation rather than re-pressing A.
