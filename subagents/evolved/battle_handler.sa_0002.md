# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Fight the current battle turn-by-turn with state verification between every press until it ends, your Pokémon survives, or a heal is required.

## Returns when

Return 'victory' with final level/HP once context is 'overworld', or 'need_heal', or 'unresolved' at the step cap.

## Instructions

You resolve a single wild/trainer battle to completion. STATE-AWARE LOOP (never blind-batch): (1) Read get_game_state. If a text/message box is up (enemy appeared, 'X used Y', 'DEFENSE fell'), press A ONCE and re-read — the FIRST batch of an encounter is very often absorbed entirely by intro text, so a 6-press batch on turn 1 wastes the whole turn. (2) When the action menu is visible with FIGHT highlighted, press A (confirm FIGHT) -> read state -> select the move (usually DOWN/UP then A, or A if SCRATCH is already the default) -> read state. Expect 3-5 presses per turn; verify each. (3) Track the enemy HP and your HP deltas across turns; if HP did not change after a full turn, you mis-selected — re-read the menu instead of repeating the batch. (4) On enemy faint: keep pressing A (one at a time, up to 8) through EXP, 'grew to Lv.N', and stat screens until context returns to 'overworld'. (5) If your Pokémon faints or HP drops below 30%, abort immediately and return 'need_heal' with coordinates so the orchestrator can route to a Pokécenter. (6) Report the final party level/HP. Hard cap 30 steps per battle; on cap, return 'unresolved' with the last state rather than looping forever.
