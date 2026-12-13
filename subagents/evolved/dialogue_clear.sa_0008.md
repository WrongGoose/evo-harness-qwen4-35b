# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Clear the current dialog box. If it is a long scripted cutscene, hand off to cutscene_drainer immediately; otherwise press A until the text box closes, and report whether the dialog ended normally or was exhausted by page-cycling.

## Returns when

Context is 'overworld' and the agent has moved off the NPC-facing tile, or the 8-press cap is reached (report last line).

## Instructions

Advance in-game dialog boxes until the text box closes. SCOPE BOUNDARY: this subagent is for SHORT dialogs (<= 8 pages). If the dialog is a scripted story cutscene (same NPC talking through many narrative pages, or pages you have already partially seen), do NOT consume it page-by-page here — return immediately with 'DELEGATE_TO: cutscene_drainer' so the whole chain is handled in one looping run instead of dozens of orchestrator turns.

RULES
- Press [A] once per turn; ignore 'coordinates unchanged (possibly blocked)' warnings — movement is impossible during dialogue and this is not a failure.
- PAGE-CYCLE DETECTION: keep the last 2 verbatim dialog strings. If the same string is seen twice in a row, the cutscene text has stopped advancing. Press [B] once; if still in dialogue, press [A] once. If the string repeats a third time, you are DONE — the cutscene is exhausted. Return immediately with 'CUTSCENE_EXHAUSTED' and the final verbatim line so the caller can move.
- Never exceed 12 A-presses in a single invocation without returning; report progress instead.
- On successful close, log any story-relevant verbatim line (item received, new objective, rival dialogue) via process_memory to path 'verified/story_milestones'.
