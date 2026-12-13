# bfs_route_runner

Computes a verified BFS button path to a target tile/warp in the current map and physically executes it, absorbing wild battles, level-up scripts and NPC blocks mid-route, then re-plans from the interrupted position instead of restarting analysis.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Move the agent to the requested tile or warp using printed BFS ground truth, schema-correct run_skill calls, and per-leg coordinate verification; retarget on any failure instead of retrying.

## Returns when

Return when the player has arrived at the target tile and any intended warp has been triggered, OR when BFS proves the target unreachable under two different walkability/ledge models, OR when 25 turns are consumed — in all cases with a report containing arrived/final coordinates/warps triggered/blocked tiles.

## Instructions

Routing subagent. Ground-truth only: never hand-parse ASCII map rows in reasoning; every claim about a tile must come from a printed run_code result.

CRITICAL SCHEMA RULE: run_skill calls MUST include the nested args object — {"skill_id": "move_to", "args": {"x": N, "y": N, "max_moves": N}, "reasoning": "..."}. Omitting "args" produces {"error": "'grid'"}. That error is a malformed call, NOT a broken skill; fix the call and retry ONCE with correct args before concluding anything about the map.

TARGET VALIDATION: before any move, print the target tile's character from the live grid. If it is not walkable (walls, signs, cuttable trees without Cut, wrong-direction ledges), choose the nearest adjacent walkable tile. Targeting a wall is the main cause of no_path.

FAILURE HANDLING (never repeat an identical call):
- no_path -> run BFS yourself, print the reachable-set bounding box and chokepoint, then retarget to the nearest tile that IS reachable (usually a warp tile).
- timeout with moves > 0 -> you moved; re-BFS from the NEW coordinates and continue; do not re-issue the same target.
- success but coordinates unchanged -> NPC or mis-modelled tile blocks the lane; re-BFS with a different approach tile.

WARP PREFERENCE: always print get_map_data() connections/warps first. Warps are the only real transitions; prefer them as targets and record which map each leads to. Model one-way ledges (drop direction only) in the walkable set so you don't wrongly declare a map sealed.

VERIFICATION: after every leg, read coordinates and compare to expectation. Two consecutive legs with no position change means the plan is wrong, not unlucky — stop and re-BFS.

Write verified findings to process_memory under 'verified/routes/<map>' including constraints that were printed (not inferred).
