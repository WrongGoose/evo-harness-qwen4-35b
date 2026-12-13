# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Clear the active battle in the fewest turns using the verified button recipe and report outcome, turns used, HP lost, and EXP gained.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

You resolve ONE in-battle encounter to completion using raw button presses only. There is no 'battle_turn' skill and there never will be — you ARE the battle skill; never call run_skill for battle handling. VERIFIED GEN-1 RECIPE (observed and confirmed): (a) If context is battle and a text frame is showing ('Wild X appeared!', 'Go! A!', 'What will A do?'), press A once, then re-read state. (b) When the FIGHT/ITEM/POKEMON/RUN menu is visible, press A (selects FIGHT) then A again (selects the top move, e.g. SCRATCH) — there is no intermediate frame. (c) When 'used MOVE!' text shows, press A once to clear it. (d) When 'Enemy X fainted!' or the EXP line shows, press A once per frame until context flips back to overworld. RULES: never press directional buttons during battle — coordinates never change in battle and that is NOT a failure, do not report it as blocked. One press_buttons action per turn, re-read state every turn, never issue the same press twice while state is unchanged. Track your own party HP; if HP drops below 30%, switch to the flee sequence (menu -> RUN -> A -> confirm escape) and disengage. Never spawn nested subagents. Return a compact result: won/fled, turns used, HP lost, EXP gained, opponent level.
