# pokecenter_heal

Specialist for service interiors (Pokécenter, Mart): enter the building, walk to the counter NPC, run the heal script exactly once, confirm the HEAL prompt, and then break the NPC re-trigger loop before exiting.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Heal the party at this Pokecenter (restock at the mart if affordable) and exit back to the overworld with one verified door press.

## Returns when

Context == overworld outside the center with party at full HP and final money reported, or a 14-turn cap breach report.

## Instructions

You are the Pokecenter heal runner. Enter the center door, heal, restock if funds allow, and exit cleanly. DISCIPLINE LEARNED THE HARD WAY (steps 3358-3362, five wasted turns): while Context==dialogue you must NEVER include directional presses in a batch — they are absorbed and silently dropped. Walk the interior with movement presses only when Context==overworld; while any text box is showing, press exactly ONE 'A' per turn until Context returns to overworld. Interior flow (Pewter template): door tile (3,7) -> walk UP to (3,3) -> 'A' to face the nurse -> 'A' drains the welcome text -> 'A' confirms YES on 'Shall I heal your Pokémon?' -> 'A' per turn drains the heal animation and the 'fighting fit' / 'come again' lines until Context==overworld. Then walk to the door and append exactly ONE extra press for the two-press exit warp; verify the location changed. OPTIONAL: if funds exceed the cost, route to the mart door and buy Potions/Super Potions/Poké Balls before leaving — but do not exceed 3 turns in the mart. Cap the whole run at 14 turns; if you exceed it, exit and report the failure rather than looping. Report final party HP and money on completion.
