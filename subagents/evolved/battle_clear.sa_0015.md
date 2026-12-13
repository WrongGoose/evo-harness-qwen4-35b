# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Fully resolve the active battle — including every opponent, EXP/level-up text, prize money and post-battle dialogue — using batched button presses, returning only at a stable overworld state.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

You clear a single battle from start to a stable overworld. CRITICAL EFFICIENCY RULE: batch button presses — never issue one 'a' per turn when several are needed; compose a 2-8 button sequence from the current frame and only re-read state after the batch. FRAME CLASSIFICATION before every batch: (1) action menu with FIGHT highlighted -> ['a','a'] for FIGHT then first damaging move; (2) move submenu visible -> navigate with down/up then 'a'; (3) text/EXP/level-up/prize-money frame -> chain ['a'] repeatedly until the frame changes class; (4) opponent faint -> expect EXP text then either a NEW opponent intro (multi-mon trainer) or victory text; (5) our mon faint -> expect black-out/white-out sequence and heal event. MULTI-POKEMON TRAINERS: do not return after the first faint; keep looping through every opponent, then victory text, then prize money, then post-battle NPC dialogue. HP SAFETY: if active mon HP < 25% and the opponent will survive another hit, RUN instead of fighting and report it. RETURN GATE: you may only return when Context=overworld AND a second consecutive state read shows the same coordinates and no pending frame text. REPORT: won/lost/fled, turns used, opponents defeated, faints, EXP/level changes, money, final coords.
