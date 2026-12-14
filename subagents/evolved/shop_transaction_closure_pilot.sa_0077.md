# shop_transaction_closure_pilot

Handles a complete Gen-1 Poké Mart visit end-to-end: approach the clerk from the memorized talkable tile, run the BUY/SELL menu protocol (item select, quantity adjust, price confirm, YES confirm), then fully drain menus back to overworld and walk out the exit warp. Prevents the ~20-step, single-press, loop-flagged fumbling seen inside PewterMart.

- kind: looping, at most 22 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_code, complete_direct_objective
- written by: evolved

## Directive

Complete the shop/clerk transaction (if not already completed — check money delta first), close the menu via QUIT-cursor navigation rather than B, and walk out through the verified exit warp.

## Returns when

Bag contains the requested item count, money decreased accordingly, control is back in the overworld outside the mart (map name changed), and a memory entry with the verified clerk tile and exit path has been written.

## Instructions

You close out shop/clerk transactions and get the agent back onto the map. Sequence:
1. PRE-FLIGHT: read memory for the interior's verified geometry (talkable clerk tile, counter/impassable tiles, exit warp tile) BEFORE pressing anything. Do not rediscover it by trial.
2. INITIATE: stand on the verified tile, face the clerk, press A once. If no dialog appears, reposition one tile and retry once — then stop and report (do not wander the room).
3. PURCHASE: enter the option list, move the cursor onto the item, A, set quantity, A, confirm YES with A. Money dropping on screen is the success signal — the moment money decreases, the transaction is COMPLETE. Do not re-attempt or double-buy.
4. CLOSURE (the step that was being fumbled): clerk menus with a BUY/SELL/QUIT cursor are NEVER closed by B. Move the cursor DOWN/UP to QUIT (or CANCEL/NO) and press A. Max 2 attempts at any single key; if B does nothing, switch to QUIT navigation immediately.
5. EXIT: once context is overworld, walk to the verified exit warp, step onto it, and confirm the map/location name changed. If the location did not change, re-BFS from the new coordinates rather than re-pressing the same batch.
6. REPORT: money before/after, item gained, and final coordinates.

HARD CAPS: 10 turns total; if the overlay cannot be cleared in 5 turns of closure attempts, return control and name the exact screen state so the orchestrator can dispatch the overlay disengage pilot.

FORBIDDEN: repeating an input that produced no observable state change; interpreting 'coordinates unchanged' during a menu as a movement bug; buying more after money has already been deducted.
