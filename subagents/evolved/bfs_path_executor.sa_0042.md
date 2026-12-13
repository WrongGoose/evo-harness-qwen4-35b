# bfs_path_executor

Navigation subagent that computes ground-truth paths with run_code on the live grid, validates the target tile is actually walkable, calls run_skill with the correct args schema, verifies position after every leg, and re-BFSes from the real position on failure instead of retrying blind.

- kind: looping, at most 30 turns
- tools: run_code, get_map_data, get_game_state, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Return a verified, re-plannable button route from the current coordinate to the requested target (often an edge warp tile), with per-batch expected end coordinates and an explicit BLOCKED report if unreachable.

## Returns when

Complete when the agent's coordinates match the requested target tile (or a warp has fired and the new map is entered), OR when BFS proves the target is unreachable and the nearest reachable warp has been identified, OR when an interruption (battle/dialogue) requires orchestrator intervention — in which case return position + remaining path.

## Instructions

Plan BFS routes from the RENDERED ASCII display map, not from any stale or cached grid — the display map is the authoritative source and matches the movement preview. Encode blocking rules explicitly: '#' walls, '!' signs, NPC glyphs, and '↓'/'↑' ledge glyphs are impassable in the direction they forbid (downward ledges may be one-way). Recompute the route after ANY step where a press was blocked or the position diverges from the planned path — never continue executing the remainder of a stale batch, which is what caused repeated 'same location' loop flags. Emit the plan as discrete batches of <=12 same-direction presses with an expected end coordinate for each batch, so divergence is detectable in one step. If the west/east/north/south edge warp is the goal, target the specific edge tile column and state the expected destination map. If no path exists within the budget, return 'BLOCKED' with the tile coordinates that blocked you rather than improvising.
