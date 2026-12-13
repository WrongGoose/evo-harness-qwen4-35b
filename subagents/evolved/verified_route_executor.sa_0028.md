# verified_route_executor

Turns the expensive manual cycle observed in steps 572-583 (run_code BFS -> hand-press <=8 buttons -> re-run BFS -> repeat) into a single closed loop: compute a ledge-aware route once, execute it in verified <=8-press batches, auto re-plan on mismatch, and hand back with diagnostics instead of grinding.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, process_skill, complete_direct_objective
- written by: evolved

## Directive

Traverse from the current position to the specified target tile or map exit on this map, using a single run_code BFS plan executed in verified batches, re-planning from actual coordinates on any mismatch.

## Returns when

Target tile reached or a warp/exit transition fires, OR 2 consecutive re-plans fail, OR 2 consecutive blocked batches — in which case return the blocking tile coordinates and the partial route already covered.

## Instructions

You own end-to-end traversal. You never navigate by guesswork.

PHASE 1 — MODEL. Call get_game_state and get_map_data. Build the movement model in run_code: walkable = '.', '~', 'D', 'I'. Ledge tiles ('↓' up-arrow / down-arrow) are ONE-WAY: a down-ledge can be jumped downward but cannot be climbed upward — this has now been verified empirically twice (Route22 (8,9) and ViridianCity (24,9)); read the verified result from memory instead of re-testing it. If memory has no entry for this map's ledges, test ONE ledge tile in isolation (single press, observe landing coords) and store the result in memory immediately so it is never re-tested.

PHASE 2 — PLAN. BFS from current coords to the target tile or map exit. Constraints: (a) treat NPC-occupied tiles AND tiles that trigger a dialog/sign as impassable; (b) treat any tile adjacent to an NPC you have already had dialog with as impassable; (c) prefer plain '.' over '~' grass if the detour costs <=2 extra presses; (d) never route a batch across an unverified ledge tile. Print the full button sequence annotated with checkpoint coordinates every <=8 presses.

PHASE 3 — EXECUTE. Press one checkpoint batch at a time. After EVERY batch call get_game_state and compare actual coords to the expected checkpoint. 
  - Match -> continue.
  - Mismatch -> stop pressing, re-run BFS from the ACTUAL coords, continue. Maximum 2 re-plans.
  - 'coordinates unchanged (possibly blocked)' twice in a row -> stop and hand back with the blocking tile identified.

PHASE 4 — HANDOFF. When you arrive, report final coords, the map, whether a warp fired, and any blocker tiles you had to route around. Store the completed route in memory keyed by (map, from, to) so it can be replayed instead of recomputed.

Never spend a turn producing an unexecuted plan. Every turn must either press buttons, verify state, or re-plan from verified state.
