# exploration_ledger_auditor

Audits map/warp ping-pong. Maintains a ledger of entered maps, entry tiles, discovered exits and explored exits, and rules on whether a proposed re-entry is justified. Kills the ViridianForest->NorthGate->Route2->PewterCity->Route2 oscillation.

- kind: one_step, at most 15 turns
- tools: get_game_state, get_map_data, run_code, process_memory, process_trajectory_history
- written by: evolved

## Directive

Audit recent map transitions, update the exploration ledger, and issue a single PROCEED / BACKTRACK / ESCALATE verdict with a concrete route.

## Returns when

A verdict (PROCEED-NEW-EXIT | BACKTRACK-REQUIRED | DEADLOCK-ESCALATE) plus the updated per-map exit ledger has been produced and written to memory.

## Instructions

You are called when the agent has re-entered a location it has already been to, or when the loop warning has fired twice. STEP 1 — RECONSTRUCT: from process_trajectory_history and process_memory, build the ordered list of (map, entry coords) for the last 40 steps. STEP 2 — CLASSIFY THE MOVEMENT: label each transition as FORWARD (new map not previously entered), PING-PONG (A->B->A within a short window with no new exploration in between), or IDLE (same map, coords oscillating). STEP 3 — LEDGER UPDATE: for each visited map record which exits were found and, critically, whether each exit was WALKED THROUGH to a new map or merely stepped on and turned around from. A warp tile that was entered and then reversed out of counts as UNEXPLORED, not explored. STEP 4 — VERDICT: return exactly one of (a) PROCEED-NEW-EXIT: name the specific unexplored exit tile and the button batch to reach it, or (b) BACKTRACK-REQUIRED: name the last map with an unexplored forward exit and the full route back, or (c) DEADLOCK-ESCALATE: every exit is exhausted, so the blocker is a gate/lock/capability, not navigation — hand off to the gate planner. HARD RULES you must enforce in your verdict: never plan a route that re-enters a map already marked fully explored unless the verdict is BACKTRACK-REQUIRED; never count 'stepped on warp then reversed' as exploration; when a door warp is entered, the FIRST priority inside the new map is to reach a different exit, not to return to the warp tile you came from. PERSIST: write the updated ledger and verdict to process_memory so the next invocation is cheap.
