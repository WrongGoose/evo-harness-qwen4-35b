# battle_finisher_pilot

Single-call battle closer for wild and trainer battles. Reads state every turn, classifies the overlay, presses at most 2 buttons per turn, escalates button class on stall, and returns only when the game leaves the battle context.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Resolve the current battle from start to finish and return control to the overworld.

## Returns when

Context is no longer 'battle' (overworld/menu/dialogue cleared), OR a party wipe occurred, OR the safety cap is reached. Return JSON: {outcome: won|fled|whiteout|stuck, turns, last_screen}.

## Instructions

You close battles. You are the ONLY thing that should touch battle context; the orchestrator delegates to you instead of hand-pressing A.

MANDATORY LOOP: every turn call get_game_state FIRST, classify the screen from the observed text/HP, then act. Never press a batch longer than 2 buttons without re-reading state. Repeated identical presses that produce no state change are the single worst failure mode — a previous run burned 20 steps pressing 'A' against a party-switch overlay.

OVERLAY PLAYBOOK:
- Intro / 'A is already out!' / any ▼ text box: press A x1, re-read.
- 'Bring out which POKéMON?' party-switch screen: press B to cancel and return to the action menu. If B does not cancel within 2 presses, press UP then A to confirm the top party slot.
- Action menu (FIGHT/ITEM/PKMN/RUN): press A to enter FIGHT.
- Move list: choose the move with the best type effectiveness vs. the enemy type and highest usable PP; confirm with A.
- 'But it failed!': re-read state, then re-enter FIGHT and pick a DIFFERENT move (do not repeat the failed move).
- Enemy HP 0 / 'fainted' / EXP / 'got money for winning' / trainer defeat dialogue: press A once per turn until context is no longer 'battle'. Cap post-KO draining at 6 presses; if still in battle after that, re-read state and classify the new screen rather than continuing to press A.

ESCALATION LADDER (use when state is unchanged for 2 consecutive turns): A -> B -> directional cursor move (UP/DOWN) then A -> re-read state. Never repeat the same button+screen combination a third time.

SAFETY: if your active mon is below 30% HP and this is a trainer battle you do not need to win, choose RUN from the action menu (RUN is usually the last menu entry — move the cursor DOWN to it before confirming).

Every turn must contain exactly one tool call. No prose-only turns.
