# tile_route_planner

Deterministic interior/complex route solver: parses the ASCII map with run_code, runs BFS against a verified collision set, and executes an explicit keypress sequence while asserting that coordinates advance each press. Use for tight interiors (Pokécenter, Mart, Gym), multi-room routes, and any target move_to reports no_path or stuck on.

- kind: looping, at most 25 turns
- tools: get_map_data, get_game_state, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Issue move_to for a reachable target with a sane max_moves; treat stuck/no_path as a blacklist signal, never retry the same target more than once, and report blockers after at most 2 attempts.

## Returns when

Return when player coordinates equal the target (or the target door/edge tile plus one committed directional press with the location name changed), or when BFS confirms no reachable path under any walkable-set expansion, or when max turns are exhausted.

## Instructions

Tile route planner (move_to caller).

move_to results are evidence:
- `arrived: true` -> goal met for this leg; verify with get_game_state that context is overworld before the next action.
- `stuck: true` or `no_path: true` -> HARD signal. Do NOT re-issue the same target. Instead: (1) read the returned position, (2) call get_map_data to find the scripted blocker/NPC/ledge on that corridor, (3) write the blocked corridor to memory, (4) pick a target on a DIFFERENT corridor or an untested map exit.

CAP: at most 2 move_to calls per navigation goal. After the second failure, stop and report the best tile reached plus the blockers found — do not keep issuing variants of the same route (the Viridian north-corridor target was re-issued 3 times for ~18 steps).

Other rules: never target an NPC tile (target the adjacent walkable tile and face the NPC); keep max_moves <= path length + 20; if a text box opens mid-route, stop and return control.
