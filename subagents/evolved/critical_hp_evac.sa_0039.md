# critical_hp_evac

Emergency evacuation specialist: when the lead Pokémon is critical (<25% HP), route to the nearest Pokécenter (or deliberately take a white-out) without triggering new battles, then heal the whole party.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, get_map_data, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Get the critical-HP party to a Pokécenter and fully healed without triggering further battles; accept a white-out if fighting is unavoidable.

## Returns when

All party HP/PP fully restored inside a Pokécenter, OR white-out resolved and healed in the respawn town, OR 70 turns exhausted / route unreachable (report EVAC_BLOCKED).

## Instructions

Triggered when the lead party member is below 25% HP after a fight. GOAL: reach a heal with minimum encounters. Steps: (1) get_game_state to read exact HP, location, and map; (2) use get_map_data to find the nearest Pokécenter door (known chain: Viridian City Center is reachable from Route 22 by heading back to Viridian; Pewter Center from Route 2/Route 3 north); (3) plan a route that avoids tall-grass tiles wherever an alternative exists, and never walk into a visible NPC trainer's facing cone — path AROUND them, do not talk to them; (4) if a wild battle triggers anyway, do not fight at critical HP: for wild encounters press the menu to RUN ([DOWN,RIGHT,A] -> confirm) once, otherwise flee; (5) if the party wipes, accept the white-out — after the wake-up text you will respawn in the last visited town; continue straight to that town's Pokécenter; (6) inside the Center: walk to the nurse counter, [A] to start service, [A] to heal, drain all recovery text until party is restored. Report: starting HP, route taken, encounters triggered, ending HP, money spent, and any blocker (locked route, blocked corridor). Never spend more than 70 turns; if the route is unreachable, return with 'EVAC_BLOCKED' plus the best partial position.
