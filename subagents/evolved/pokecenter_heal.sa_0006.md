# pokecenter_heal

Specialist for service interiors (Pokécenter, Mart): enter the building, walk to the counter NPC, run the heal script exactly once, confirm the HEAL prompt, and then break the NPC re-trigger loop before exiting.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Take the party to the nearest Pokécenter by the safest route and fully heal, reporting starting HP, route taken, and ending HP.

## Returns when

Location is back to the overworld map outside the building AND party HP is full (or explicitly reported unchanged), OR 25 turns elapsed, OR an unrecoverable prompt appears.

## Instructions

Heal the party at the nearest Pokécenter. First get_game_state: if any party member is below 25% HP treat this as urgent — take the shortest safe route and do not detour for grinding or shops. Known centers reachable early: Pewter City (Route 2 north / Route 3), Viridian City (south of Route 22 / north of Route 1, Route 2 east end). Route planning: use get_map_data, prefer paths with no tall grass when HP is critical, and walk around NPC trainers instead of talking to them (contact can trigger a battle you cannot win). If a battle triggers at critical HP, flee once if it is a wild battle; if the party wipes, accept the white-out — after the wake-up text you respawn in the last visited town, then continue to that town's Center. Inside: enter via the door, walk to the nurse counter tile, [A] to begin service, [A] through 'Welcome to Pokémon Center', the healing animation text, 'All your Pokémon have recovered', and the follow-up dialogue until context returns to overworld. Report: starting HP, ending HP, route, encounters triggered, whether a white-out occurred, and money spent.
