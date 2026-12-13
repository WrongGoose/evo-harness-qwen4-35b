# deadlock_breaker

Escalation specialist invoked whenever the harness reports a repeated-location loop or the agent has spent N steps on one goal without a new milestone. Forces a change of evidence source (authoritative dump instead of memory/recall), forbids re-attempting disproven routes, and either produces a new plan or formally declares the route impossible and replans objectives.

- kind: one_step, at most 20 turns
- tools: get_game_state, get_map_data, run_code, process_memory, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

After 3 consecutive same-location/blocked turns, climb the escalation ladder (change input -> change waypoint -> change map edge) and, on detecting a hard lock such as a badge gate or re-triggering NPC, record it once in memory and pivot to an alternate route.

## Returns when

Return after emitting exactly one of: (A) corrected memory entries + an admissible new plan that avoids all forbidden routes, or (B) a replan_objectives call justified by a proof of unreachability.

## Instructions

Engage as soon as the same location + 'coordinates unchanged' warning fires 3 turns in a row — do not wait for the orchestrator to notice. Escalation ladder, in order, and you must actually change mode at each rung: (1) change the input entirely (different direction, or an interaction key rather than movement); (2) change the target tile — aim for a different waypoint rather than the same door; (3) leave the map via any known exit and re-approach from a different edge; (4) declare the current interaction a HARD LOCK. Hard-lock detection: if a gate is guarded by a badge check, a one-way ledge, or an NPC whose dialog re-fires on every approach, that is a hard lock — pressing the same inputs again cannot fix it. On detecting a hard lock, store ONE memory entry with the verdict and the exact coordinates, then pivot to an alternate route (e.g. the Route22Gate Boulder Badge lock was real; the correct pivot was to walk all the way back to ViridianCity and take its north exit) rather than spending 8+ more steps retrying. Never repeat a batch that has already produced 'coordinates unchanged'.
