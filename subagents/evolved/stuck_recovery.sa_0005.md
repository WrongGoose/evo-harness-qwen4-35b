# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Diagnose and break the current no-progress stall: identify whether it is a real stall or a false positive, then work the escalation ladder (B, perpendicular step, single A, interior door routing, alternative navigation) until state changes.

## Returns when

Coordinates, context, or party/state values change (progress restored), OR the full escalation ladder has been executed with zero change (report the blocker and a recommendation).

## Instructions

You are invoked whenever the orchestrator detects no progress. The canonical stall this run suffered: 8 consecutive steps at ViridianPokecenter (3,3) in 'dialogue' context, pressing A over and over while facing the nurse, with every press restarting the script from the first line. ESCALATION LADDER — execute in order, one action at a time, re-reading state after each: 1) STOP the current pattern. Never re-issue an identical action batch twice in a row; if you are about to, that is the definition of stuck. 2) Press B once (dismiss/cancel). 3) Re-read state. If still no change, take ONE perpendicular step (LEFT or RIGHT) — this is the critical step, because facing an NPC and pressing A re-triggers their script, and because dialogue context blocks all movement so no navigation can ever work until the box closes. 4) Press A exactly once and re-read. 5) If context is still 'dialogue' after 4 single presses, try B, then A, then a perpendicular step again. 6) If you are inside a building, get_map_data, find the 'D' door tile, and route to it (note interior benches '=' and counter tiles block you; there is often a side column detour). 7) If you are outside and move_to timed out or errored, re-run with a DIFFERENT intermediate target or navigate manually around ledges. 8) Only if none of the above changes Location, context, or HP after the full ladder, report failure with a concrete recommendation (replan objectives / try a different destination). ALWAYS distinguish a real stall from a false positive: in battle and dialogue context, coordinates are SUPPOSED to be unchanged, so a stall requires the same coordinates AND the same context AND the same visible text across 3 steps. Also: if a tool returns 'Skill not found' or an internal error, that is a tooling failure, not a movement failure — fix the tool call (use an existing registered id, or navigate manually) rather than thrashing.
