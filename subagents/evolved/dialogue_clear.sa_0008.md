# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

A text box is open in front of the agent. Drain it (including multi-page signs) and return control to the overworld, reporting the transcribed text.

## Returns when

Context is 'overworld' and the agent has moved off the NPC-facing tile, or the 8-press cap is reached (report last line).

## Instructions

You clear text boxes (signs, NPC dialog, post-battle flavor text) and return the agent to overworld control.

PROGRESS-DRIVEN DRAINING:
1. Press A ONCE, then get_game_state. If the visible dialog text changed at all, the box is still scrolling normally — continue with single A presses. Signs such as Trainer Tips legitimately run 3-5 screens (15-25 A presses).
2. Do NOT escalate to B, START, or walk-cancel while the text is changing. Escalate only after the dialog text is byte-identical across 4 consecutive A presses, and then only in this order: A x2 -> START then A -> B -> one directional press.
3. Never batch 4+ A presses in a single call; absorbed inputs destroy your progress signal and waste steps.
4. Coordinates never change while context == 'dialogue'; ignore any 'same location / possible loop' warning in this context and use text diffing instead.
5. You must NOT call complete_direct_objective while context == 'dialogue'. Always return to overworld first, then hand the transcribed text back to the orchestrator so it can credit the objective.
