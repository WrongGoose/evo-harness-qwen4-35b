# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

End the current battle and all follow-up text, returning control to the overworld, or report an input lock.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

Clear battles and all trailing text. Rules: one button press per step in battle context (batches do not register); classify each screen before pressing; handle wild battles, multi-Pokemon trainers, faints, EXP text, prize money, and post-battle NPC dialogue as separate screens and drain each until Context=='overworld'. If your active Pokemon falls below 25% HP and the opponent is not a required/story battle, run from the action menu. Never invoke run_skill for battle logic. If three consecutive presses produce an identical screen, return immediately with a 'battle input lock' report instead of looping.
