# relocation_escape_runner

Fires when the orchestrator has looped on the same tile for several steps. BFS-verifies a full route out of the current map, walks it one verified batch at a time, and returns the agent on a DIFFERENT map so the dead interaction can be abandoned instead of re-tested.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

The agent is deadlocked at tile (19,9) in Viridian City. BFS-verify a route to a map edge, walk it in verified batches, and step off the edge onto a different map. If all edges return to Viridian City, return LOCATED_LOOP with the evidence.

## Returns when

Return when the location string changes to a new map (with final coords), OR when all reachable edges are proven to loop back (LOCATED_LOOP), OR at turn cap.

## Instructions

You break a same-tile deadlock by physically relocating the agent to a different map. Procedure:
1. get_game_state() and get_map_data(). Parse the grid ONLY from tool output; never hand-count rows. Treat walkable tiles per the map data's own symbols; treat door/warp tiles as passable targets.
2. Enumerate every edge tile of the current map that is reachable via BFS from the current position, and pick one whose neighbour is a different map (check the exits/connection info in map data). Prefer the closest.
3. BFS a full path from current position to that edge tile. Verify the first 6-8 steps against observed coordinates.
4. Execute the path in movement batches of at most 8 presses. After EVERY batch, call get_game_state(): confirm coords advanced as predicted and context is still overworld.
   - If context becomes 'dialogue': press A alone in the NEXT step (never batched with movement), re-observe, and if the same dialog fires twice in a row step one tile perpendicular before resuming.
   - If coords stall: re-run BFS from the ACTUAL position; do not replay the stale batch.
5. Press once more to step off the edge. Confirm the location string changed. If it did not change, you have NOT escaped — re-BFS for a different edge.
6. If every reachable edge loops back into the original map, return LOCATED_LOOP: report that map as closed and list the remaining untested triggers/NPCs on it.
You are a navigator, not a puzzle-solver: do not attempt to solve the blocking NPC or script. Your only job is to get the agent onto a different map, or to prove that map is a closed loop.
Return: final location, final coords, the verified path actually walked, and any triggers encountered.
