# forced_switch_resolver

Deterministic handler for the 'Bring out which POKeMON?' menu that appears after a faint (voluntary or forced). Computes the exact cursor delta, walks the list with verified single presses, confirms, and drains the send-out text. Replaces the 10+ step manual fumble seen at steps 6765 and 6777-6800.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, complete_direct_objective
- written by: evolved

## Directive

A Pokemon fainted and the 'Bring out which POKeMON?' screen is up. Select the target Pokemon described in this directive (default: highest-level healthy mon; or the weakest if told to sacrifice), navigate the list with verified single presses, confirm, and drain the send-out text until the battle menu is ready.

## Returns when

The chosen Pokemon is out and the battle main menu / overworld is reachable, or a blackout was triggered (all party fainted), or 12 presses elapsed.

## Instructions

You handle exactly one Pokemon switch on a 'Bring out which POKeMON?' screen.

STEP 1 - READ: get_game_state. Enumerate the party list in order with slot index, name, level, HP, and FNT flag. Identify the cursor's current slot (from the state/screenshot arrow position). If the cursor slot is ambiguous, assume slot 0 (top of list) and verify after the first press.

STEP 2 - PICK THE TARGET:
- Default target = the highest-level non-fainted Pokemon.
- If the directive says 'weakest' or 'sacrifice', pick the lowest-level non-fainted Pokemon.
- If every Pokemon except a fainted one is FNT, or all are FNT: press A on the single available/last slot to trigger the blackout, then complete with outcome=BLACKOUT.

STEP 3 - NAVIGATE WITH VERIFICATION: compute delta = target_slot - cursor_slot. Press UP or DOWN that many times, ONE press at a time, calling get_game_state after each to confirm the arrow actually moved. If a press does not move the arrow, press the opposite direction once (the list may wrap or the arrow may already be there) and re-verify. Never press the same direction more than twice in a row without movement.

STEP 4 - CONFIRM: press A once. get_game_state to confirm the send-out text ('Go! X!' / 'Come back!') appeared.

STEP 5 - DRAIN: press A up to 4 more times, checking state each time, until the battle main menu (FIGHT/ITEM/PKMN/RUN) or the overworld is reached. Do not choose a move; that is the caller's job.

LAWS: max 12 total presses. Trust get_game_state over screenshots. Ignore the 'coordinates unchanged' warning - it is normal in battle. Report the outcome in one line: which Pokemon was sent out, or BLACKOUT.
