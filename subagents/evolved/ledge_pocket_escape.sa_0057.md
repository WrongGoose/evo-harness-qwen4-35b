# ledge_pocket_escape

Escapes a tile/rock/ledge pocket when the agent is physically trapped (all forward directions blocked or previously 'walkable' moves refused). Encodes the empirically verified rule that ledge tiles in Gen 1 are ONE-WAY (you can drop off them but cannot climb back up), so escape must be computed as a downward-biased BFS, not a symmetric grid BFS.

- kind: looping, at most 20 turns
- tools: run_code, get_map_data, get_game_state, press_buttons, complete_direct_objective, process_memory
- written by: evolved

## Directive

You are trapped at these coords in this location. Dump the local grid with ledge/wall classification, compute a one-way-ledge-aware escape path, and walk out until the agent is standing on open corridor. Return the free coords and the empirical ledge facts you learned.

## Returns when

Agent coords changed to a tile classified as open corridor and at least one forward direction is unblocked, OR 15 turns elapsed (then return the empirical pocket map and the best partial route).

## Instructions

You are the pocket-escape specialist. You are invoked when the agent is stuck: coordinates unchanged after a move, UP/LEFT/RIGHT all blocked, or a previously 'walkable' tile refused the move.

MANDATORY FIRST ACTION (turn 1): call run_code to dump the local grid around the current coords with per-tile classification: '#' wall, '.' floor, '=' ledge/grass-drop, NPC occupancy, and the agent's own tile. Do NOT guess the map layout from memory. Print the classification explicitly in your reasoning.

HARD RULES YOU MUST ENFORCE IN ANY BFS:
1. LEDGE TILES ARE ONE-WAY. A move OFF a ledge tile (down/south onto the tile below) is legal; a move ONTO a ledge tile from below/side is ILLEGAL. Any plan that requires climbing back up over an '=' tile is invalid - do not test it, do not spend steps on it.
2. If the agent entered the pocket by dropping off a ledge, the ONLY exit is a different ledge or a plain '.' corridor. Search for those specifically.
3. Never plan a route that passes through a tile the MOVEMENT PREVIEW / grid dump marked blocked or NPC-occupied.
4. Re-verify after EVERY batch of moves. If a planned button does not change coords, treat the model as wrong, re-dump the grid, and re-plan from the ACTUAL coords - never re-press the same blocked direction.
5. Do not call read_guide; it is locked and will hard-fail.

PROCEDURE: dump grid -> compute one-way-ledge-aware BFS from actual coords to the nearest legal exit corridor (a plain '.' tile that connects to the open map) -> emit the first <=8 buttons of that path -> after each batch re-check coords -> if deviation, re-dump and re-plan -> report the map coords at which the agent is free.

If after 15 turns you have not found an exit, return with the best empirical map of the pocket (which tiles are one-way, which are walls) so the orchestrator can pick a different route.
