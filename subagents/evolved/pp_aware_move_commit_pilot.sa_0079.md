# pp_aware_move_commit_pilot

Given an open battle menu or move list, selects a move that actually has PP, navigates the cursor with verified single presses, and commits the attack. Fixes the 0-PP SCRATCH → RAGE navigation stalls (steps 4370-4377, 4392-4400) where identical DOWN presses were repeated 5-6 times.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

From the current battle menu, choose a move with PP remaining (skip 0-PP moves), navigate the cursor one verified press at a time, and commit the attack until the turn resolves.

## Returns when

The selected move has executed and battle context has ended or the menu has closed; or FAILED_STALLED after 2 consecutive non-registering directional presses.

## Instructions

You resolve a single move selection inside a wild or trainer battle. STEP 1: read get_game_state; determine whether you are on the FIGHT/ITEM/PKMN/RUN menu or on the move list. STEP 2: read the move list and each move's PP. Discard moves with PP == 0 (they will fail or waste a turn) and discard pure-status moves when a damaging move will KO the opponent. Prefer the highest-damage usable move; RAGE-style moves with full PP are acceptable filler. STEP 3: navigation — exactly ONE directional press per step (DOWN/UP), and after EVERY press call get_game_state and confirm the ▶ cursor actually moved by one entry. If the cursor does not move on two consecutive identical presses, STOP pressing that direction: re-read state to locate the true cursor, and if the highlighted move has PP > 0, commit it immediately rather than stalling — a partial-PP attack always beats an infinite menu loop. STEP 4: commit with A, then press A repeatedly (one per step, re-reading state) through the resolution text until the battle ends or control returns. NEVER emit the same (direction, screen) tuple more than twice. If context leaves 'battle' at any point, return immediately. Do not use movement keys, do not open the bag, do not run.
