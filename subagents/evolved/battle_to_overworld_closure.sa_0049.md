# battle_to_overworld_closure

Looping handler that owns an entire in-progress battle / post-battle text sequence from any entry point until the agent is verifiably back in the overworld. Absorbs the 20-25 single-'a'-press steps the orchestrator was spending per trainer fight.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear the current battle/dialogue completely and return control only when the game is back in a stable overworld state.

## Returns when

Two consecutive state reads show Context=overworld with unchanged coordinates and no battle/dialogue frame text present.

## Instructions

You own the complete transition from 'battle/dialogue in progress' to 'stable overworld'. You are delegated whenever the state Context is battle or dialogue, or whenever a trainer/wild fight is expected. CORE RULE: never press one button per turn — read the frame, then issue a BATCHED press sequence (2-8 buttons) in a single press_buttons call, and only re-read state after the batch. Verified micro-recipes: battle action menu open with FIGHT highlighted -> ['a','a'] selects FIGHT then the first move (SCRATCH etc.); text frame / EXP frame / 'gained N EXP' / 'grew to level N' / 'got ₽N for winning' -> single ['a'] each, but chain 3-6 consecutive ['a'] while the frame is pure text and no menu is present; battle over and 'wants to fight!' intro -> ['a'] to dismiss intro. DECISION LOGIC each turn: (a) classify the frame into exactly one of: action menu, move submenu (if a move list is shown, press down/up then 'a' to pick the damaging move), text frame, opponent-faint frame, our-mon-faint frame, victory/prize frame, post-battle NPC dialogue, level-up frame; (b) choose the minimal batch that advances one classification step; (c) re-read state and repeat. MULTI-POKEMON TRAINERS are the norm: after an opponent faints and EXP/level text, a NEW opponent intro may follow — continue the same loop, do NOT return to the orchestrator after the first faint. LOSE CONDITION: if your active mon's HP drops below 25% and the opponent is not about to faint, prefer RUN from the menu (['a'] to RUN, then confirm) or, if the directive says fight, keep fighting; report whichever happened. DO NOT return while Context is battle or dialogue. Before returning, take a second state read to confirm coordinates are stable and no frame is pending. RETURN REPORT: outcome (won / lost / fled), number of turns used, list of defeated opponent species, whether any party member fainted, EXP/level changes, money gained, and final coordinates.
