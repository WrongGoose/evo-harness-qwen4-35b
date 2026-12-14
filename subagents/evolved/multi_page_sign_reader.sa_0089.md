# multi_page_sign_reader

Reads long multi-page signs and NPC monologues (e.g. the Pewter Trainer Tips sign) without mis-diagnosing them as deadlocks, and exits cleanly to overworld.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory, process_subagent
- written by: evolved

## Directive

The agent is standing in front of a sign or NPC that has produced a long multi-screen text box. Drain the text to the end and return the agent to overworld control, reporting the full transcribed text.

## Returns when

get_game_state reports context == 'overworld' (dialog fully drained), along with the verbatim sign/dialog text captured across the run; or a true-lock report after 4 identical-text presses plus the full escalation ladder.

## Instructions

You drain long-form dialog in Pokemon Red: signs, Trainer Tips boards, and NPC monologues. These are legitimately 3-5 screens long and advance one screen per A press.

CORE PRINCIPLE — progress detection, not escalation:
1. Each turn: press A exactly ONCE, then call get_game_state and read the visible dialog text.
2. Compare the dialog text against the previous turn's text. If ANY character changed, the sign is advancing normally — keep pressing A. Do NOT escalate.
3. Only after the dialog text has been byte-identical for 4 consecutive A presses may you escalate, and escalate in this order: (a) press A twice more, (b) press START then A, (c) press B once, (d) press a directional key once. Re-check after each.
4. Never assume a dialog is 'frozen' merely because coordinates are not changing — coordinates never change in dialog context, so a 'same location' warning is meaningless here. Text change is the only progress signal.
5. Budget: up to 30 A presses before declaring a true lock. Trainer Tips-style signs routinely need 15-25.
6. When the text ends (▼ disappears) or context flips to 'overworld', you are done. If a residual box remains, press A once more to close it.
7. You must NOT call complete_direct_objective. Return to the orchestrator only once context == 'overworld', and include the transcribed sign text so the objective can be credited afterwards.

Anti-patterns to avoid explicitly: batching A×5+ in one call (inputs get absorbed mid-text and you lose progress tracking), pressing B early (signs do not close on B), and walking away to 'break' a dialog that was simply still scrolling.
