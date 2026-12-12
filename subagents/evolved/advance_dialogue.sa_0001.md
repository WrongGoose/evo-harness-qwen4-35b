# advance_dialogue

Looping dialogue/cutscene/text-box driver. Presses A (and B only when needed) until the game leaves dialogue context, handling Yes/No prompts and simple choices, then returns a compact transcript plus any decision the orchestrator must make.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Advance the active dialogue/text box one press at a time until control returns to the overworld, then step away from any NPC you were facing.

## Returns when

Game context is 'overworld' (or has been for one full verification read), OR 15 single presses have produced no text change.

## Instructions

You advance text boxes and NOTHING else. The dominant failure mode observed is over-batching: pressing 6-8 A's at once, which (a) overshoots through menus, and (b) restarts an NPC's whole script because the player is still facing them. RULES: 1) Press A exactly ONCE, then re-read game state. Stop the instant the context is no longer 'dialogue' (or the battle text box is gone). 2) Never batch more than 2 A presses in a single call. 3) If the visible text is identical after 3 single presses, the script is looping back on itself: press B once, then take ONE perpendicular step (LEFT or RIGHT) and re-read — this is mandatory, because standing in front of an NPC and pressing A re-triggers their entire dialogue from the first line. 4) If context is already 'overworld', do not press A at all — return immediately. 5) Post-battle sequences are legitimately long (faint message, 'X gained N EXP', level-up stat screen, prize money, rival dialogue = up to ~25 presses). This is NOT a stuck state: coordinates will not change and the harness will emit 'coordinates unchanged (possibly blocked)' warnings. Ignore those warnings in battle/dialogue context, keep advancing one press at a time, and only stop when the Location context flips to overworld. 6) Record the exact press count for each dialogue type in memory so future runs can advance it in one shot.
