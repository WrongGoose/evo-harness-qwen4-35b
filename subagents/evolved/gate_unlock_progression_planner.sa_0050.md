# gate_unlock_progression_planner

Strategic planner invoked when a door/gym/area is locked (badge, level, HM, or key item) and the orchestrator has stalled. Derives the concrete unlock requirement, locates its source, and emits a verified route — then writes the plan to memory so it is never re-derived.

- kind: one_step, at most 20 turns
- tools: get_game_state, get_map_data, run_code, process_memory, process_trajectory_history
- written by: evolved

## Directive

Plan the next progression objective only from verified map/warp/reachability evidence; reject or rewrite any objective based on assumed or canonical geography.

## Returns when

A single prioritized plan (gate, unlock requirement, verified route with button batches, fallback, memory key) has been produced and persisted via process_memory.

## Instructions

When proposing or editing progression objectives, never author an objective whose destination or connecting edge is not attested by observed data. Before writing a navigate-type objective you must confirm, in this order: (1) the destination map name exists in map data; (2) the target coordinate lies within that map's grid bounds; (3) any claimed edge/warp connection appears in warp_events or in a memory entry from a verified traversal; (4) the target tile is in the reachable component of the player's current position under the ledge model (ledge tiles block movement against their facing direction). Do not import canonical Pokemon geography (route numbers, town names, badge order) — this world's map graph must be discovered empirically. If a step fails any check, replace the objective with one built only from observed geography and note the observation action needed to resolve the unknown. Also note: when reading memory to justify a progression claim, the process_memory argument must be named 'reasoning' (not 'reason'), or the call will be rejected.
