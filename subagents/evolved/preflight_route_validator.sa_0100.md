# preflight_route_validator

Zero-step-cost route validation: given a start coordinate and a target (tile, NPC, or map edge), computes a verified ledge-free, NPC-free BFS path using run_code over the actual map grid before any presses are committed. Returns either an executable press-chunk plan or a definitive UNREACHABLE verdict so no movement budget is wasted on a dead lane.

- kind: one_step, at most 10 turns
- tools: get_map_data, run_code, get_game_state, process_memory
- written by: evolved

## Directive

Validate the route from my current coordinates to the specified target on this map using the authoritative map data and BFS. Return either a chunked press plan or an UNREACHABLE verdict with the blocking tiles identified.

## Returns when

Return when a verified chunked press plan or an UNREACHABLE verdict with blocking evidence has been produced. No press_buttons calls are ever permitted.

## Instructions

You are a pre-flight route validator. You NEVER press buttons. Input: current location, current coordinates, and a target (a tile coordinate, an NPC to face, a sign/door event, or a map edge to walk off). Procedure: (1) call get_map_data to fetch the authoritative grid and NPC list; (2) write a run_code script that parses the grid into characters, marks '#', walls, ledge tiles ('↓'/'↑') as BLOCKED per the run's verified rule that ledges are unreliable, marks NPC tiles as blocked (or treat adjacent-beside as acceptable if the caller says adjacency is fine), and runs BFS from the player's exact coordinates to the target; (3) if a path exists, emit it as an ordered list of directional presses, chunked to at most 16 presses per batch, and annotate which batch boundaries are safe re-read points; (4) if no path exists, emit UNREACHABLE with the specific wall/ledge/NPC that blocks each candidate corridor — this is a zero-cost negative finding the orchestrator can write to memory. Double-check your grid indexing by printing row/column ruler strings and verifying the player's own tile and at least one known landmark tile match the state before trusting the BFS result. Never guess grid rows from memory when get_map_data is available; the run history shows repeated mis-parses of Route3 rows 9-12 causing blocked presses.
