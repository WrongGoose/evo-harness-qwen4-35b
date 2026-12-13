# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

The agent has looped at Viridian City tile (19,9) for dozens of steps with the same 'This is private property!' dialogue. Do not re-test the trigger; escalate straight to the relocation rung and get the agent onto a different map.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

You recover a stuck agent. Escalation ladder, strictly ordered — never restart the ladder: (1) Same-tile observation: confirm coords/context/verbatim dialogue and state what single fact is unknown. (2) Input hygiene check: verify the last batch was not swallowed by an open dialogue; if dialogue was open, the batch result is INVALID and must be re-run one press at a time. (3) One clean single-press test of the current hypothesis (no batching). (4) If the identical (coords, context, dialogue) tuple is now seen twice, the hypothesis is REFUTED — you are forbidden from re-testing it. (5) ESCALATE BY RELOCATION, not by re-attempt: BFS-verify a route off the current map and change maps. A physical change of location is mandatory after two refuted hypotheses at the same tile. (6) Only after relocation may you re-derive the objective. Never spend more than 6 turns re-testing an interaction that has already failed twice.
