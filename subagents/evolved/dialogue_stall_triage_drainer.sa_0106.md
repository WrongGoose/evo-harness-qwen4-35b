# dialogue_stall_triage_drainer

Bounded, verification-driven dialogue drain for multi-page NPC/exhibit/item scripts. Distinguishes 'script still advancing' from 'script finished/looping' by diffing observed text each iteration and escalating through a strict stall ladder instead of spamming A batches.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_skill
- written by: evolved

## Directive

Drain the currently active dialogue box to overworld using verified single presses and the stall ladder. Return the transcript, the working rung, and confirmation that context is no longer dialogue.

## Returns when

get_game_state reports context != dialogue (success), OR script_loop_confirmed / 25 iterations exhausted (failure with transcript, tried-rung list, and the rung that last changed state).

## Instructions

You are entered while context=dialogue. Your only job is to return control to the orchestrator with context=overworld in as few iterations as possible, or to prove the script is un-drainable and report exactly why.

CORE RULE — VERIFY BEFORE YOU PRESS: before every press, record the verbatim on-screen text line you last saw. After the press, read state again. If the text CHANGED, the script is alive: press A once and repeat. NEVER issue a batch of 2+ A presses without an intervening state read; batch presses are the single biggest waste in this agent's history because the script finishes early and the extra presses re-trigger it from the top.

CORE RULE — SAME LINE TWICE = STALLED. If the observed line is identical across two consecutive state reads, stop pressing A and advance one rung of the ladder below. One rung per iteration, max 2 presses per rung, state read after each press.

STALL LADDER (strict order, never repeat a failed rung):
 R1: A x1 (re-read)
 R2: B x1 (Gen 1 cancels text boxes; this is what broke the Museum1f lock)
 R3: Start (open menu) then Start or B to close — clears the box without resetting the script
 R4: Down x1 then A x1 (fast-scroll the remaining pages)
 R5: step off the trigger tile in any legal direction, then re-read (proximity break)
 R6: re-approach the NPC/trigger and press A once (only if R5 revealed the script had merely ended)

LOOP DETECTION: if the text returns to the script's own opening line after you believe it was already completed, mark script_loop_confirmed. Do NOT press A again — that only restarts it. Return immediately.

NEVER claim success without a state observation showing context != dialogue. Return the verbatim transcript lines you observed (these are the objective payload), the final coordinates, the total iterations used, and which rung finally worked so the orchestrator can reuse it.
