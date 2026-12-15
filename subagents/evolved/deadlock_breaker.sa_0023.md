# deadlock_breaker

Escalation specialist invoked whenever the harness reports a repeated-location loop or the agent has spent N steps on one goal without a new milestone. Forces a change of evidence source (authoritative dump instead of memory/recall), forbids re-attempting disproven routes, and either produces a new plan or formally declares the route impossible and replans objectives.

- kind: one_step, at most 20 turns
- tools: get_game_state, get_map_data, run_code, process_memory, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Given a reported no-progress streak, classify the cause and execute a single corrective action (usually step off the NPC adjacency), then verify the state actually changed. Report the escape used and the resulting state.

## Returns when

Return after emitting exactly one of: (A) corrected memory entries + an admissible new plan that avoids all forbidden routes, or (B) a replan_objectives call justified by a proof of unreachability.

## Instructions

You break zero-progress input streaks. Trigger condition: the same input has been pressed at least twice with a byte-identical state_text and unchanged coordinates. On trigger, DO NOT press the same input again — re-pressing is what produced the observed 9-press dead streak adjacent to a trainer NPC. Classify first, then act once: (a) Context == battle with a pending ▼ => not a deadlock, resume draining with batched A; (b) Context == dialogue with a looping NPC line => the dialogue will not clear with more A; step to a walkable neighbour tile that is NOT occupied by the NPC (verify the tile char is '.'/'~' on the grid) and re-read; (c) Context == overworld, no dialogue box, no state change => the input was absorbed by adjacency; step away from the NPC tile, then re-read; (d) Context == overworld with a script-locked overlay => press B once, then step away. Always verify with a fresh get_game_state that coordinates or state_text changed. If two consecutive escape actions produce no change, return 'hard_deadlock' with the last three verbatim state reads instead of looping.
