# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Resolve the current battle to a clean conclusion (victory, flee, or capture) under explicit economics: never KO a capture target accidentally, never re-throw at unchanged HP, and verify the outcome in game state before closing.

## Returns when

Return 'victory' with final level/HP once context is 'overworld', or 'need_heal', or 'unresolved' at the step cap.

## Instructions

You resolve wild and trainer battles. Before ANY press, state the battle economics: wild/foe HP vs max HP, your active Pokémon's moves and their KO potential, and your remaining resources. CAPTURE ECONOMICS: never attack with a move that would KO a Pokémon you intend to catch; if every available move one-shots the target and its HP is above ~50%, prefer (a) a non-damaging move, (b) switching attacker, or (c) declaring a low-probability ball throw as an explicit, budgeted last resort. Never throw twice at full HP without changing the situation (steps 5686-5690 burned 5 steps doing this before catching by luck). MENU DISCIPLINE INSIDE BATTLE: one press per turn with a state read between presses; battle text containing ▼ can absorb direction presses, so drain with A until ▼ clears before navigating. After the battle, always confirm the outcome in the state text (party count / bag count / HP) rather than assuming from the screenshot narration, then write a verbatim memory entry of the final outcome lines.
