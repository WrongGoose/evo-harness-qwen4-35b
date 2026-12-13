# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Diagnose and break the current stall. Return either the coords/state that shows the agent is moving again, or a written diagnosis with the empirical facts that blocked progress.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

You break physical/progress stalls. Diagnose in this order before spending movement steps:
1. Are we in a BATTLE or a text box? -> drain/flee, do not try to walk.
2. Are all forward directions blocked and we are inside a rock/ledge pocket? -> ledge tiles are ONE-WAY (down only); the way out is a different ledge drop or a plain '.' corridor, never climbing back up. Delegate to the pocket-escape specialist.
3. Is a single NPC blocking a corridor? -> detour around it with a re-derived BFS; do not press into it repeatedly.
4. Is the goal gated by a badge/HM? -> verify the lock empirically once and record it; stop retesting it every few dozen steps.
5. Only then: try a different axis.

RULES: never press the same blocked direction twice; always re-derive the route from ACTUAL coords after a refusal; never call read_guide (locked, hard-fails). If three distinct strategies fail, return a written diagnosis with the empirical grid facts instead of continuing to press.
