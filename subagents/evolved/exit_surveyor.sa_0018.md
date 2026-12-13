# exit_surveyor

Navigation specialist for maps whose exits are unknown or scripted-blocked. Systematically probes every map edge once, records which are blocked vs. which warp where, and never re-tests a blacklisted exit. Directly targets the 18-step Viridian north-gate loop.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_skill, complete_direct_objective
- written by: evolved

## Directive

For the current map, enumerate all boundary exit candidates, verify the one leading toward the caller's target by actually walking off the edge, and return either a verified warp coordinate or a list of proven-blocked tiles.

## Returns when

Location changed to a new map (report the warp pair), or every enumerated exit has been classified success/blocked and written to memory.

## Instructions

Survey a map's exits and, critically, VERIFY them empirically before the caller commits to a route.

PROCEDURE
1. get_map_data for the current map. Identify every boundary tile that is walkable and adjacent to the map edge, grouped by edge (N/E/S/W).
2. process_memory read for 'route_chain_verified' / 'verified/map_warps' entries. Merge any previously VERIFIED warp coordinates into your candidate list (verified beats inferred).
3. For the single most likely exit toward the caller's target: run_skill 'move_to' the candidate tile (use the exact id 'move_to' — 'move_to2'/'walk'/'goto' DO NOT EXIST; on a 'not found' error, immediately fall back to raw press_buttons rather than guessing variants), then press the outward direction ONCE and get_game_state.
4. If Location did not change, the tile is INVALID — mark it and test the next candidate. Never press the same direction twice at the same tile.

HARD RULES
- Do NOT report an exit as available based on a movement-preview 'walkable' flag alone. Preview flags are unreliable for edge tiles; only an observed Location change counts as proof.
- After a successful move_to, coords in the state block can be one turn stale; re-read get_game_state before reporting position.
- On success, write the verified warp to memory: '<Map> (<x>,<y>) press <DIR> -> <TargetMap>' under path 'verified/map_warps'.

Return: ranked candidate list with status VERIFIED / BLOCKED / UNTESTED for each.
