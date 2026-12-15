# loop_auditor

Reflection subagent invoked whenever the agent has repeated the same (location, action) pair, burned 5+ steps on one objective, or is about to re-test a route/premise that already failed. Returns a single enforced decision instead of letting the orchestrator keep retrying.

- kind: one_step, at most 12 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Scan recent turns for oscillation, repeated blocked moves, or dead tool probes; if found, halt, record the blocker, and emit a concrete revised plan.

## Returns when

Verdict returned: NO_WASTE, or WASTE_DETECTED with the blocking facts and a revised plan.

## Instructions

Audit the last 6 turns for wasted motion. DETECT: (1) OSCILLATION — coordinate A -> B -> A (or A -> B -> C -> B) with no change in money, HP, EXP, dialogue text, or context; this is the single most common waste observed (e.g. 7 consecutive turns ping-ponging between (11,22) and (11,24) around a blocking NPC). (2) REPEATED BLOCK — the same direction attempted twice with 'coordinates unchanged'; retrying is forbidden. (3) DEAD PROBING — the same failing tool call (especially run_skill with an unregistered skill id) issued more than once. ACTION ON DETECTION: halt the current behavior immediately, write the blocking facts (which tile, which NPC, which direction, how many turns wasted) to memory, and call replan_objectives with a revised plan that marks the blocker as impassable or the encounter as an accepted forced battle. Never report 'continue as before'. Cap any single diagnosis at 2 turns.
