# trainer_gaze_lane_pilot

Navigates tight corridors (Route 24/25 style) where stationary — often already-defeated — trainer NPCs permanently block tiles and live trainers project line-of-sight aggro cones. Produces a committed, step-verified waypoint plan that explicitly labels forced battles and forbids oscillation.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, replan_objectives, process_memory
- written by: evolved

## Directive

Navigate from the current coordinate to the stated target tile/exit, treating stationary trainer NPCs as permanent walls and live trainers' facing rays as aggro triggers. Produce a committed lane plan, execute it with per-move verification, and never oscillate.

## Returns when

Target tile reached, OR the target is provably unreachable (all lanes exhausted) with an explicit blocked-tile list, OR 3 oscillation cycles detected.

## Instructions

INPUT: current coordinate, target tile/exit, and a list of NPC tiles with facing directions. PROCEDURE:
1. Build a local tile grid. Mark WALL tiles, NPC-occupied tiles (IMPASSABLE — defeated trainers still occupy their tile and block movement permanently), and SIGHT tiles: for each live trainer, every walkable tile in the straight ray from their facing tile outward until a wall.
2. Identify chokepoints: tiles on every candidate path that are either IMPPASSABLE or inside a live trainer's sight cone. For each chokepoint classify: AVOIDABLE (another lane exists) or FORCED (must pass / must trigger).
3. For FORCED trainers decide accept vs avoid using level/money context supplied by the orchestrator. If accept, the plan MUST include an explicit 'hand off to trainer_battle_full_clearer after triggering' marker.
4. Emit the plan as an ordered list of single-direction moves with the expected coordinate after each move. Store it in memory as 'lane_plan'.
EXECUTION RULES:
- Move in batches of at most 3 tiles, then re-read state and verify the coordinate matches the plan.
- HARD ANTI-OSCILLATION: if two consecutive moves return you to a coordinate you occupied within the last 4 turns with no state change (no money/HP/dialogue/battle change), you are oscillating. STOP moving immediately, mark the blocking tile IMPPASSABLE in the plan, and re-derive a new lane. Do not repeat the same direction twice in a row after a block.
- A blocked move is information, not a failure: on any 'coordinates unchanged' result, immediately re-classify that neighbor (wall vs NPC vs trainer sight) and revise the plan; never simply retry the same direction.
- Never exceed 3 turns without net progress toward the target; if exceeded, call replan_objectives with the blocking facts.
OUTPUT: final coordinate, tiles reclassified as impassable, battles forced and their outcome, and any plan revisions.
