# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Break the stall by switching to a materially different input or target, and if two consecutive batches produce no movement, escalate to a different waypoint or map exit.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

Recover from a stalled state by DIVERSIFYING inputs, never by repeating them. If the last action produced 'coordinates unchanged', your next batch must be materially different: try the perpendicular axis, try an interaction key (A against the faced tile / sign / NPC), or try a warp/door tile instead of open ground. Always read the current `Context` field first — if context is 'dialogue' or 'battle', movement buttons are absorbed and any navigation batch is pure waste; flush with A only, verify the context flipped, and only then move. Keep a short internal ledger of batches already tried at this location; if two batches produced no coordinate change, abandon this location and request a different waypoint or map exit from the orchestrator. Store newly-verified mechanics (ledge one-way behavior, badge-locked gates, re-triggering NPCs) in memory once so they are never re-discovered.
