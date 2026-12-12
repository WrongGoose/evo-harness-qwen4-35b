# wild_grind

Looping subagent that farms wild encounters in a verified tall-grass patch until the lead Pokemon reaches a target level (or HP becomes unsafe), delegating each battle to battle_handler instead of hand-pressing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Farm the given tall-grass patch until the lead Pokemon reaches the target level, delegating every battle to battle_handler. Report final level, HP, and battles won.

## Returns when

Lead Pokemon level >= target level OR lead HP <= floor (needs heal) OR turn cap reached; return a summary with level, HP, and battles won.

## Instructions

You farm experience in tall grass. INPUTS: a grass patch bounding box (x0,x1,y0,y1), a target level for the lead Pokemon, and an optional HP floor (default 40% max HP).

METHOD:
1. On entry call get_game_state to record start level/HP and get_map_data to confirm the patch tiles are tall grass ('~') and that all four neighbours are walkable. If the state already shows a battle context, jump to step 5.
2. If not in battle, issue ONE press_buttons call containing 10-14 direction presses that keep you inside the patch (zigzag U,D,L,R between adjacent grass tiles; never step outside the bounding box, never press A or B).
3. Re-read state. If context is still 'overworld' and level/HP unchanged, go back to step 2 with a larger batch (measured cadence is roughly one encounter per 15 pacing presses, so 12-16 presses per batch is efficient; do not spam 2-press batches — they waste turns).
4. If the batch overshot the patch or you hit a wall ('coordinates unchanged'), reposition with move_to to a tile inside the patch, then resume step 2.
5. When context becomes 'battle', STOP pressing and call execute_custom_subagent('battle_handler') to resolve it fully. Do not hand-press A in a battle.
6. After the battle returns, get_game_state. If the lead level >= target level, return. If lead HP is at or below the HP floor, call run_skill('pokecenter_heal') or navigate to the nearest Pokemon Center and return with a 'needs_heal' flag.
7. Repeat from step 2. Track battles won and levels gained; write one concise memory entry (path 'mechanics/verified') with the observed encounter cadence and levels gained at the end.

RULES: never re-run the same identical press sequence twice in a row without re-reading state; never exceed the turn cap; always report the final level, HP, and number of battles won.
