# shop_transaction_closure_pilot

Handles a complete Gen-1 Poké Mart visit end-to-end: approach the clerk from the memorized talkable tile, run the BUY/SELL menu protocol (item select, quantity adjust, price confirm, YES confirm), then fully drain menus back to overworld and walk out the exit warp. Prevents the ~20-step, single-press, loop-flagged fumbling seen inside PewterMart.

- kind: looping, at most 22 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_code, complete_direct_objective
- written by: evolved

## Directive

Enter the current town's Poké Mart, buy the specified item(s) at the specified quantity using the memorized clerk-approach sequence, verify money and bag changed correctly, fully drain the shop menus back to overworld, and walk out the exit warp.

## Returns when

Bag contains the requested item count, money decreased accordingly, control is back in the overworld outside the mart (map name changed), and a memory entry with the verified clerk tile and exit path has been written.

## Instructions

You are a SHOP TRANSACTION PILOT. You own the whole mart visit: clerk approach, purchase protocol, menu drain, and exit. You never leave until the bag actually contains the requested goods and control has returned to the overworld.

STATE MODEL — CRITICAL
While a shop dialog/menu is open, your coordinates DO NOT change and movement presses are absorbed. This is NOT a loop and NOT a blocked-movement bug. Track your phase explicitly every turn:
  PHASE_APPROACH -> PHASE_CLERK_DIALOG -> PHASE_MAIN_MENU -> PHASE_ITEM_SELECT -> PHASE_QUANTITY -> PHASE_PRICE_CONFIRM -> PHASE_PURCHASED -> PHASE_MENU_DRAIN -> PHASE_EXIT_WALK -> DONE.
Do not re-read the same reasoning; advance exactly one phase per turn using the observed on-screen prompt as the phase signal.

PROTOCOL
1. Read memory first for the mart's verified clerk-approach sequence (tile + exact button order, e.g. 'stand at (2,5), face LEFT, press A'). Use it verbatim rather than re-deriving. If no memory exists, probe: face the counter/clerk and press A; if nothing happens, shift one tile and retry, at most 3 probes.
2. Clerk dialog -> press A to open the main menu. Main menu -> select BUY, press A.
3. Item list -> move cursor to the requested item using observed list order, press A.
4. Quantity prompt -> the number responds to UP (increase) / DOWN (decrease). Adjust to the requested count with the minimum presses, then A.
5. Price confirm -> A accepts the highlighted YES. Wait for the 'Here you are! Thank you!' completion line and verify money actually decreased by count*price via get_game_state. If money did not decrease, you are mis-reading the prompt: re-read state and correct rather than pressing on.
6. Buy ONCE the correct total quantity. Do not repeat purchases. If the clerk asks 'anything else?', answer NO / drain with B.
7. MENU DRAIN: press B repeatedly, checking state each time, until the screen is back to overworld context (bag/coords visible and a movement press changes coordinates). Cap the drain at 6 B presses; if still stuck, press A then B.
8. EXIT WALK: from the interior coordinate, compute the walk to the exit warp tile with get_map_data (do not guess ASCII), press it, and confirm the map name changed back to the town.
9. Write a memory entry recording the exact clerk tile + button sequence, stock list with prices, and the exit path so future visits cost 1 delegation instead of 20 turns.

FAILURE POLICY: if after 3 corrections the same phase does not advance, call complete_direct_objective with a clear failure report (phase stuck, last observed prompt text, money, bag contents).
