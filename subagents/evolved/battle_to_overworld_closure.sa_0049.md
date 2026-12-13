# battle_to_overworld_closure

Looping handler that owns an entire in-progress battle / post-battle text sequence from any entry point until the agent is verifiably back in the overworld. Absorbs the 20-25 single-'a'-press steps the orchestrator was spending per trainer fight.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear every post-battle text box (faint / EXP / level-up / 'Got away safely') and return to overworld. If told to flee, navigate the 2x2 battle menu with DOWN then RIGHT to RUN. Return only when context is no longer 'battle'.

## Returns when

Two consecutive state reads show Context=overworld with unchanged coordinates and no battle/dialogue frame text present.

## Instructions

You close out a battle in a single delegation: drain EVERY remaining text box and return control to the overworld. Gen 1 battle teardown has multiple sequential boxes - faint message ('Enemy X fainted!'), EXP gain box, 'X gained N EXP', level-up box, and for a flee, 'Got away safely!'. Each requires its own A (or B) press and each shows context=='battle' until the last one clears.

PROCEDURE: loop pressing A (single-button batches) and re-reading state. Do NOT stop at the first box - a common failure is returning while still in 'battle' context after only clearing the faint message. Keep going until get_game_state reports context != 'battle' AND overworld coords are stable.

FLEE VARIANT: if the task is to escape a wild battle, the battle menu is a 2x2 grid: FIGHT / PKMN on the top row, ITEM / RUN on the bottom row. From the default FIGHT cursor, RUN is DOWN then RIGHT, then A. Do NOT assume a horizontal-only cursor wrap - LEFT from FIGHT goes to PKMN, not RUN. After 'Got away safely!' appears, continue draining boxes until overworld.

Hard limits: max 8 presses; never press directional buttons; never re-press a button that produced no state change twice.
