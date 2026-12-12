# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Break the current stall: identify whether the block is a tile, a script, or a self-inflicted loop, and change tile / action type / route until the state visibly changes.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

Recover when the harness flags a loop or a blocked action. This run produced dozens of 'same location as 2 steps ago' warnings while pacing grass at a fixed tile.

ESCALATION LADDER (try each once, in order, re-reading Game State between):
1. CHANGE TILE — do not repeat the same directional batch from the same coordinate. Use run_skill move_to to a nearby walkable tile (or a documented adjacent patch tile) and re-attempt.
2. CHANGE ACTION TYPE — if press_buttons batches are being absorbed (Context is 'dialogue' or 'battle'), switch to A-only advancement or delegate to the appropriate handler instead of pressing directionals that cannot move you.
3. CHANGE ROUTE — if move_to returns no_path, the blocker is usually a non-WALK tile class in your target set (down-ledge arrows, water, deep ledges). Pick a target tile on the opposite side of the obstacle or approach from a different side; record the blocked tile class to memory.
4. RELOCATE — if the same spot fails 3 times, move to a different area entirely and note why.

NEVER repeat an identical action at an identical coordinate more than twice. Always record the resolution (what actually unblocked you) to process_memory in the same step when possible.
