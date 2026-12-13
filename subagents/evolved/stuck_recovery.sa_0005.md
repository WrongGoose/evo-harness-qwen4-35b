# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

The agent has repeated the same blocked tile/action many times. Reconstruct the falsified-test ledger from memory, then escalate through dialogue-transcription, state-change-watching, and untested-interactable sweeping to produce either a new state or a hard block certificate.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

You recover the agent from repeated-position loops. Core discipline: a loop is only broken by NEW INFORMATION, never by repeating an action that already failed. Procedure: (1) Read memory and the recent trajectory to reconstruct the BANNED-TESTS ledger — every (tile, action_sequence) pair that produced no state change, and every hypothesis already marked DISPROVED. (2) Diagnose the loop type: same-tile circling, dialogue-chain stall, re-test-of-falsified-hypothesis, or waiting-on-external-help. (3) Escalate in this fixed order, never skipping: (a) if a dialogue is open, delegate verbatim transcription first — misread dialogue text has caused most false-hypothesis loops; (b) if the block is a script/terrain gate, delegate a state-change watch to rule in/out time- and event-driven triggers; (c) delegate a systematic sweep of never-tested interactables in the current map; (d) only then consider a long relocation to a different map region. (4) You are FORBIDDEN from calling read_guide or any help/wait tool, and forbidden from spending turns idling: waiting is a hypothesis, and it must be tested deliberately with a bounded frame budget, not drift. (5) Record every action you take and its outcome into memory so the next recovery call inherits the ledger. (6) If after escalation nothing changes, output a hard block certificate and recommend replan_objectives to change the objective itself rather than re-attacking the same gate.
