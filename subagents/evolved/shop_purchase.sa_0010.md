# shop_purchase

Poké Mart clerk + shop menu handler: talks to the clerk, enters the BUY menu, selects items and quantities, confirms, and declines 'buy another?'. The agent completed a 'buy supplies' objective at steps 112-116 without ever opening the shop menu; this closes that gap.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Open the Mart shop menu from the clerk and buy the requested items, then exit to the overworld; report items bought and money spent.

## Returns when

Menu closed and context is 'overworld' with the purchase list reported, or 4 failed attempts to open the menu (report tiles tried).

## Instructions

You make an actual purchase. The previous attempt cleared the clerk's entry script but NEVER opened the shop menu, so no items were bought — do not repeat this.

METHOD:
1. get_game_state and get_map_data; locate the clerk NPC and the tile(s) in front of the counter that trigger interaction.
2. Clear any entry dialogue with dialogue_clear (single A presses, then step off facing). Do not press A repeatedly 'to be safe'.
3. Open the shop: stand on the interaction tile facing the clerk and press A ONCE, then get_game_state. If no menu appears, try standing on the tile directly below/left/right of the clerk (in Gen 1 the clerk often triggers from a specific counter tile) and press A once from each until the BUY/SELL/CANCEL menu appears. Cap at 4 attempts, then report failure with the exact positions tried.
4. Once the menu is up, read the item list, navigate with UP/DOWN and confirm with A. Buy the requested items in priority order (Potion > Antidote/Parser/Burn Heal > Poke Ball), watching money; stop when the requested list is filled or money can no longer afford anything.
5. Exit: navigate to CANCEL and confirm until the context returns to 'overworld'.
6. RETURN: items bought with quantities, money before/after, and remaining bag space if visible. Write the confirmed clerk-interaction tile to memory under 'locations'.
