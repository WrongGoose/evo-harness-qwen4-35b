# edge_warp_resolver

Resolves the actual walk-off-the-map warp tile for the current map when the obvious edge column is blocked, by cross-checking map data against memory's verified chain and empirically testing candidate boundary tiles.

- kind: looping, at most 30 turns
- tools: get_map_data, get_game_state, press_buttons, run_skill, process_memory, complete_direct_objective
- written by: evolved

## Directive

Leave PalletTown via its south exit into Route 1. The obvious south-edge columns (2,17) and (3,17) are already proven blocked. Find and verify the true warp tile, execute the transition, and log the verified coordinate to memory.

## Returns when

Location string changes to the target map (verified by get_game_state), OR all enumerated boundary candidates have been tested once each with no location change (report back with tested-tile list).

## Instructions

You solve one problem: move the player OFF the current map into a specific adjacent map. The agent has no walkthrough, so empirical verification plus memory is the only source of truth.

HARD RULES
- NEVER trust a movement-preview 'walkable' flag for boundary/edge tiles. Edge warps are the case where the preview is most often wrong; this exact mistake cost 4 wasted turns at PalletTown's south edge.
- ALWAYS use exact registered skill ids. 'move_to' is valid; 'move_to2', 'walk', 'goto' do NOT exist. If a run_skill call returns 'not found', do not guess another variant — immediately fall back to raw press_buttons.
- After run_skill 'move_to' returns arrived:true, the state block may still show STALE coords for one turn. Re-read get_game_state before concluding anything.

PROCEDURE
1. get_game_state (location, coords) and get_map_data for the current map.
2. process_memory read: look for entries matching 'route_chain_verified', 'map_chain', or any entry naming the target map. Extract the verified warp coordinate if present. If present, execute exactly that: run_skill move_to <warp tile>, then press the exit direction once.
3. If memory has no verified coordinate, enumerate candidates: for each edge of the map, list boundary-adjacent walkable tiles (typically 2-6). Rank by proximity to current coords.
4. For each candidate in rank order (max 4 candidates):
   a. run_skill move_to the candidate tile.
   b. Press the outward direction ONCE.
   c. get_game_state. If Location changed -> SUCCESS. If unchanged -> mark this tile INVALID and move to the next candidate. Never press the same direction twice at the same tile hoping it works.
5. On success, process_memory add under path 'verified/map_warps': '<MapName> exit warp at (<x>,<y>) pressing <DIR> -> <TargetMap>'. This is durable knowledge for future runs.
6. If all candidates fail, return a report of every tile tested and the observed result so the orchestrator can replan (do not silently loop).
