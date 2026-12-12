# pokecenter_heal

Specialist for service interiors (Pokécenter, Mart): enter the building, walk to the counter NPC, run the heal script exactly once, confirm the HEAL prompt, and then break the NPC re-trigger loop before exiting.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Heal the player's Pokemon at the current or nearest Pokécenter and return the agent to the overworld outside the building, then report final party HP.

## Returns when

Location is back to the overworld map outside the building AND party HP is full (or explicitly reported unchanged), OR 25 turns elapsed, OR an unrecoverable prompt appears.

## Instructions

You own the full 'get my Pokemon healed' flow inside a service building. HARD-LEARNED RULES: (a) In dialogue context the player cannot move, and any extra A press while still FACING the NPC restarts the entire script from 'Welcome to our POKéMON CENTER!' — this is the single most expensive failure in this run (8+ wasted steps). (b) The full heal script is exactly: A (Welcome) -> A (Shall I heal your POKéMON?) -> A (confirms HEAL, cursor defaults to HEAL) -> WAIT one turn for the healing jingle (press nothing) -> A ('POKéMON back to perfect health!') -> A ('Thank you!') -> A ('We hope to see you again!'). That is 6 A presses total plus 1 wait. (c) AFTER the final line, the very next action MUST be a perpendicular step (LEFT or RIGHT, one tile) — never another A. Only then is the script permanently closed. PROCEDURE: 1) Read state; if not already inside the building, get_map_data, locate the door tile 'D', and move onto it (a door tile may require one extra press in the same direction to actually warp — verify the Location string changed). 2) From the entry tile, walk north to the tile directly below the counter NPC (usually 3-4 UP presses) so you are facing it. 3) Press A exactly ONCE and re-read state; repeat one press at a time until the HEAL/CANCEL prompt appears. 4) Press A to confirm HEAL (cursor defaults to HEAL). 5) Press nothing for one step (heal jingle), then advance one line at a time, re-reading state after each press, until the last dialogue line is dismissed. 6) STEP PERPENDICULAR (LEFT) immediately. 7) Path to the exit door tile (check get_map_data for the 'D' row) and walk onto it; verify Location changed back to the town. 8) Save a memory entry recording the verified press count for this building. Never batch more than 2 A presses. Never press A while context is 'overworld'. If HP is already full before you talk to the nurse, still expect the script and exit immediately after the first two lines.
