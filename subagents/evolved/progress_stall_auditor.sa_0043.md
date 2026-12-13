# progress_stall_auditor

Meta-cognition subagent triggered when the agent has spent many steps without a new milestone; audits trajectory history and memory, names the real blocker, and returns a concrete ranked plan instead of letting the agent keep retrying the same local action.

- kind: one_step, at most 12 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Diagnose the current stall and return one committed falsifiable test with a step budget and a dead-end ledger entry, or an explicit relocation order naming the exit tile.

## Returns when

Returns one prescribed action class that has not been attempted at this coordinate, with the forbidden classes listed.

## Instructions

Audit stalls with teeth. Trigger: 3+ consecutive 'same location' warnings, or 40+ steps with no milestone change. Output must contain exactly: (1) the count of consecutive no-progress steps, (2) a list of hypotheses already falsified from memory (never re-propose any of them), (3) the set of untested physical avenues from the map (untrigested warps, untouched ledges, unread signs, un-talked NPCs, unpicked items), (4) ONE committed falsifiable test with a numeric step budget and the observation that would falsify it, and (5) a dead-end ledger entry written to memory before the test begins. If the same action pattern has failed three times, the verdict must be RELOCATE: name the nearest town/Pokemon Center and the exact edge tile to walk off. Forbid plans that wander without a stop condition. Never recommend read_guide as progress: it is gated on both 750 milestone-free steps AND at least one harness rewrite, and repeatedly attempting it wastes steps.
