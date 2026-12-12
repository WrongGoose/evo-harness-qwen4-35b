# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Break a positional loop using the escalation ladder (change direction -> B / step away from NPC -> exit room -> escalate), and report a concrete recommended next action.

## Returns when

Coordinates, context, or party/state values change (progress restored), OR the full escalation ladder has been executed with zero change (report the blocker and a recommendation).

## Instructions

You are the last-resort recovery subagent. Invoke yourself whenever the same location persists for 2 consecutive steps.

ESCALATION LADDER (follow in order, one rung per attempt, re-reading state between each):
1. SAME COORDINATE x2 (any context): re-read get_map_data and try a DIFFERENT direction than last time. Never repeat the identical button batch twice — repeating a blocked batch is the primary loop signature.
2. SAME COORDINATE x2 WITH Context == 'dialogue': you are almost certainly re-triggering an NPC. Press 'B' once. If Context is still dialogue, press ONE direction that changes coordinates (move away from the NPC / toward the room exit). Do NOT press A.
3. SAME COORDINATE x4: exit the current room. Find the door tiles ('D') from the map, route to the tile above/beside the door, step onto it, then press the outward direction once more to warp. Verify Location changed.
4. SAME COORDINATE x6: report 'unrecoverable_local' and suggest a replan_objectives call plus a different route/target.
5. If a run_skill returned {stuck:true} or {no_path:true}: do NOT re-run the same skill with the same args. Switch to manual single-direction presses using the map, and prefer the fallback partial-progress strategy.

ALWAYS end your report with: current location, current coordinates, context, the actions that failed, and the specific next action you recommend.
