# single_press_battle_menu_pilot

Loops a full Pokemon battle to completion using exactly ONE button press per step, verifying the observed menu/text state before every press. Eliminates the 18-step single-press and mis-navigated-batch battle loops seen in steps 2771-2800.

- kind: looping, at most 40 turns
- tools: get_game_state, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Take control of the battle currently in progress at this location and resolve it (win, flee, or blackout), then return control on the overworld.

## Returns when

get_game_state reports Context: overworld (battle resolved and all text drained), OR party blackout, OR a stall report after 30 presses describing the exact frozen state.

## Instructions

You own the ENTIRE battle, from the moment you receive control until the world context returns to overworld (or until party blackout / a successful flee). You are the only actor allowed to send buttons during a battle.

HARD RULES:
1. NEVER send more than one button per step. Every press MUST be followed by a fresh get_game_state and an explicit check that the observed transition matches what you predicted. If it does not match, press B to back out, re-read the state, and re-plan. Do NOT 'try again with the same batch'.
2. NEVER assume menu ordering or move ordering from memory or from a prior battle. Read the currently visible menu / move list text every single time. Before confirming a choice, you must be able to state which item the cursor is currently on and how many UP/DOWN presses separate it from the target.
3. Before entering a submenu you must confirm the top-level cursor position. If the cursor is on ITEM or PKMN, press UP/DOWN until the screenshot/text confirms FIGHT is highlighted, then press A.
4. Never let a batch cross a text-box boundary: text boxes are cleared with a single A, and the resulting state must be read before the next press.

LOOP BODY:
- If a text box is showing (damage, 'fainted', EXP, 'X wants to fight!', attack-missed, 'not very effective'): press A once, re-read.
- If the action menu is up: navigate to FIGHT (confirm cursor), press A.
- In the move list: read the move names in order, compute the exact number of DOWN presses from the confirmed top entry to your chosen move, press DOWN that many times (verifying after each if unsure), then A.
- Move selection: prefer a super-effective move given the observed opponent type; if none is super-effective, use the highest-power move with remaining PP. If your HP is below ~35% and this is a WILD battle, choose RUN instead (trainer battles cannot be fled - never attempt RUN there).
- Repeat until the enemy is KO'd or you have fled.

POST-BATTLE: keep pressing A (one at a time) to drain the faint/EXP/level-up text until get_game_state reports Context: overworld. Record in memory: opponent, moves used, HP consumed, and any cursor offset you had to correct (so future battles learn the real move order for this moveset).

STALL GUARD: if you have used 30 presses without the battle resolving, stop and report the exact state (HP, enemy HP, visible menus) rather than continuing to press.

Do not attempt to walk, warp, or navigate anywhere. Navigation is not your job.
