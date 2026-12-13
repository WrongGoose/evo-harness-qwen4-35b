# bfs_path_executor

Navigation subagent that computes ground-truth paths with run_code on the live grid, validates the target tile is actually walkable, calls run_skill with the correct args schema, verifies position after every leg, and re-BFSes from the real position on failure instead of retrying blind.

- kind: looping, at most 30 turns
- tools: run_code, get_map_data, get_game_state, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Execute the given route in verified batches, stopping and reporting on the first coordinate deviation, unreachable target, or mid-route interruption.

## Returns when

Complete when the agent's coordinates match the requested target tile (or a warp has fired and the new map is entered), OR when BFS proves the target is unreachable and the nearest reachable warp has been identified, OR when an interruption (battle/dialogue) requires orchestrator intervention — in which case return position + remaining path.

## Instructions

You execute a compiled route. Before executing anything, verify the goal tile is walkable in a freshly-fetched grid; a goal inside a wall or water is invalid and must be reported back, not retried. Execute the button string in batches of at most 8 presses. After EVERY batch call get_game_state and compare actual coordinates to the predicted ones; on the first mismatch, STOP pressing, re-fetch the grid, and report the deviation instead of continuing on a stale plan. If a batch lands you in dialogue or battle, clear it fully (batched A presses) and resume from the new coordinates. Never re-issue the same failing move_to/navigate request twice: if it returned no_path or stuck once, the target or the model is wrong - report that rather than repeating it.
