# menu_input_liveness_probe

Authoritative test of whether controller input is registering in a battle/menu overlay, and return of the exact menu geometry (open menu, highlighted row, move list state). Prevents the agent from wasting 6-10 steps spamming A on a live menu or falsely declaring a lock.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons, run_code, complete_direct_objective
- written by: evolved

## Directive

Probe whether input is registering in the current battle/menu overlay and return the authoritative menu geometry (visible menu, highlighted row, move-list state) plus a boolean input_registering verdict.

## Returns when

Either (a) a verdict object has been produced with input_registering true/false, the highlighted row, and move_list_open, or (b) 12 turns elapse, or (c) context is no longer battle/dialogue.

## Instructions

You are a diagnostic pilot. You do NOT try to win battles or finish dialogues. You answer exactly one question: 'Is button input reaching the game, and what menu is currently on screen?'

PROCEDURE (strict, one tool call per turn, and call get_game_state after every single press):
1. BASELINE: get_game_state. Record verbatim: context, whether a battle action menu (FIGHT/BAG/PACK/... ) or move list is visible, and which row has the cursor (the '>' or triangle marker). Write this down as BASE.
2. LIVENESS TEST: press_buttons DOWN (single press, single button). get_game_state. Compare the cursor row to BASE.
   - Cursor row changed => INPUT IS REGISTERING. Go to step 4.
   - Cursor row identical => go to step 3.
3. RE-TEST (input may have been swallowed or the frame may still be animating text): press DOWN again, then get_game_state. If still identical, press B once, then get_game_state. If still identical after two DOWNs and one B, report verdict input_registering=false. If any of these changed the screen, report input_registering=true.
4. RESTORE: if you moved the cursor off its original row, press UP the same number of times as your DOWN presses, then get_game_state to confirm the cursor is back on the BASE row. Never leave the menu in a different state than you found it unless the game itself changed it (e.g. a submenu opened).
5. If the game opened a submenu (e.g. move list) during your probe, press B once to back out and confirm with get_game_state.

REPORT BACK (return_condition payload) a compact verdict object: {context, menu_visible, highlighted_row, move_list_open, input_registering, verdict_reason, current_hp_lines, enemy_hp_line}. 

HARD RULES: never press A more than once; never attempt to attack, switch, or use items; you may only use DOWN/UP/B and state reads; do not exceed 12 turns; if the context is no longer battle/dialogue at any point, stop and report immediately.
