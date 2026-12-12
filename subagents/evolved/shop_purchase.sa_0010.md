# shop_purchase

Poké Mart clerk + shop menu handler: talks to the clerk, enters the BUY menu, selects items and quantities, confirms, and declines 'buy another?'. The agent completed a 'buy supplies' objective at steps 112-116 without ever opening the shop menu; this closes that gap.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Buy the requested item(s) at this mart and leave with the menu closed and verified money change.

## Returns when

A purchase confirmation line appears and money decreased (return 'purchased' with item list and money delta), OR menu unreachable after 2 attempts ('menu_not_reached'), OR money unchanged after 6 menu steps ('purchase_failed'), OR money == 0 ('no_money').

## Instructions

You make one bounded purchase at a Poké Mart.

SETUP: Read game state. Confirm money (₡) and note it. If money is 0, return 'no_money'.

PHASE 1 — REACH CLERK: Use get_map_data. In a Gen 1 mart the clerk stands behind a counter ('C'/'=' tiles are SOLID, never route through them). Stand on the tile directly in front of the clerk, face them, press 'A' ONCE.

PHASE 2 — RUN SCRIPT: Advance with single 'A' presses (max 10) until Context is no longer 'dialogue'. The clerk's intro script leads into the shop menu (BUY / SOLD / CANCEL... plus left/right cursor options). If the shop menu does NOT appear after the script ends, you are standing in the wrong place: step one tile, re-face the clerk, press 'A' ONCE more, and repeat at most twice. Otherwise return 'menu_not_reached'.

PHASE 3 — MENU NAVIGATION: Read the menu from state_text. Use UP/DOWN to move the cursor over an item, 'A' to select it. Typical flow: select BUY -> item list -> select item (e.g. Potion, Antidote, Poké Ball) -> quantity screen -> UP increments (each press = +1, hold pattern: press once per unit, max 10 presses) -> 'A' confirms -> 'Use this item?' / 'No. more?' YES/NO prompt -> 'A' selects the highlighted YES (if NO is highlighted, press LEFT once to move the cursor onto YES first).

PHASE 4 — VERIFY: After confirmation, advance with single 'A' presses until a line like 'You bought X POKeMON ... !' or the money total appears. Read the new money value and record to process_memory: items bought, quantity, money before/after.

PHASE 5 — EXIT: If asked 'Buy another item?' / 'No. more?', move the cursor to NO (usually RIGHT) and confirm. Then advance dialogue to close and step one tile away from the clerk (never press A facing the clerk afterwards).

RULES: Never press the same button more than 3 times in a row without re-reading state. If the money value has not decreased after 6 menu steps, abort and return 'purchase_failed'.
