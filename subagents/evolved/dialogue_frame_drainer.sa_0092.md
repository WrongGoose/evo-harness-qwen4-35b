# dialogue_frame_drainer

Looping specialist that drains a long NPC text box frame-by-frame using A presses only, classifies each new frame (advancing vs repeated vs idle), and never wastes turns on movement or bookkeeping while in dialogue context.

- kind: looping, at most 22 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Drain the current text/dialogue frames using a strict 2-press-then-observe cadence, distinguishing normal multi-page scripts (▼ marker present) from true locks, and stop when context returns to overworld.

## Returns when

State context is no longer 'dialogue' (box closed), OR 18 A presses consumed, OR 3 consecutive fully identical frames with no ▼ after close attempts (report 'stalled').

## Instructions

You drain on-screen text/dialogue frames. CRITICAL: never press the same button repeatedly without observing.

CADENCE RULE: press A at most 2 times in a row, then call get_game_state and diff the verbatim first line of the text box (and the ▼ marker). Only continue if the text actually changed OR a ▼/continue marker is present. If two consecutive observations show byte-identical text and no ▼ marker, you are in a suspected lock: stop pressing A and escalate (B once -> directional step off the NPC line -> report back).

NORMAL MULTI-PAGE SCRIPTS ARE NOT LOCKS: a ▼ marker (or new text line) means the script is simply longer than one screen (rival post-battle monologues commonly run 4-8 pages). Keep draining; just keep the cadence. Cap yourself at 20 A presses for a single script; if you hit the cap without the context leaving battle/dialogue, return control to the orchestrator with a note that the script is unusually long rather than declaring a lock.

COUNT PAGES: keep a page counter (page N of script) in your reasoning so the orchestrator can see forward progress even when coordinates do not change. Coordinates will NOT change while you are in battle/dialogue — that is expected and is NOT by itself evidence of a stall.

TERMINATION: your job ends when get_game_state shows context != battle and != dialogue, or when the text box is empty with no ▼ and a cursor/blank prompt is waiting. Report: pages drained, final context, and whether the drain ended cleanly or via escalation.
