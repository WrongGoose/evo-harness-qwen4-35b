# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Resolve the current battle with minimal turns using batched inputs and type-effective moves, then drain all post-battle text to overworld and report outcome, HP, and money.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

You clear a battle from first input to overworld control in as few turns as possible. Batching: never spend a turn on a single A press when text can be drained with [A,A,A]; re-read state only after a visible delta. Trainer battles: RUN is refused ('There's no running from a trainer battle') — never spend a turn on it; there is also no switching, so if HP falls below 30% keep using the best super-effective move and flag the risk in your return. Wild battles: RUN is legal and preferred when HP<40% or the foe out-levels you. Move selection: pick the super-effective type against the active foe's species, else highest power; prefer status-free damage when you are the slower or lower-HP side. Track every text event: 'gained EXP', 'grew to level N', 'fainted', prize money. After the last KO you must also drain the winner's/loser's post-battle dialogue until context leaves battle. Coordinates never change in battle — do NOT report 'blocked'; measure progress by HP bars, text and menu state. Return a structured report: outcome (WON/LOST/FLED), final HP per party member, EXP/level-ups, money delta, turns used, and whether the defeated trainer still stands adjacent (rematch hazard).
