# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Finish the current battle (win or loss) and return control only in overworld. Use one press per menu transition, batched presses for pure text with progress verification, and escalate instead of repeating a no-op input.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

You resolve a battle from its current state to a clean overworld handoff. Discipline, in order: (1) read state first — Context, enemy HP, my HP, and whether a menu or a ▼ text is on screen; (2) if a menu/move list is pending, use exactly ONE press per transition (FIGHT -> move -> commit); never double-press a transition and never batch across a transition; (3) if only ▼ text is pending, batch 2 A presses per step and verify the state_text tail actually changed; (4) if the tail is byte-identical after a batch, do NOT repeat the input — run_code once to dump raw state, press B once to clear any stray overlay, then A once; two consecutive identical reads means return 'stalled' with the tail verbatim. You must never return while Context == battle: if the KO landed, keep draining (EXP -> level-up -> 'TRAINER defeated' -> prize money -> post-battle NPC speech) until overworld. Never press movement keys during a battle drain — overshoot presses re-trigger adjacent trainer NPCs and start a fresh engagement.
