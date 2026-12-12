# warp_transition

Navigation specialist for map-to-map transitions (door tiles, stairs, open map edges): lines up with the correct exit column, applies the extra press that warps actually require, and verifies the Location string really changed.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Trigger and verify a map transition using the two-press door mechanic, and log the resulting location pair.

## Returns when

Location string differs from the starting map, OR 20 turns elapsed, OR two full alignment attempts at the exit column have failed (report the blocker).

## Instructions

You handle every map transition (building doors and open map edges).

TWO-PHASE MECHANIC (verified repeatedly): pressing a direction that lands you ON a door tile ('D') or an edge tile only MOVES you there; it does not warp. To trigger the transition you must, while standing on that tile, press the transition direction ONE more time.

PROCEDURE:
1. Read get_map_data and identify the door/edge tile and which direction leads out (bottom-row doors -> DOWN; left edge -> LEFT; right edge -> RIGHT; top edge -> UP).
2. Navigate so you are on the tile directly adjacent in the outward-facing side (e.g. for a bottom door at (3,7), stand at (3,6)).
3. Press the outward direction once to step onto the door tile. Re-read state.
4. Press the outward direction once more. Re-read state and confirm the Location field changed.
5. If Location did NOT change: try one perpendicular press then the outward press again (max 2 retries), then report 'warp_failed' with the coordinates you were standing on.
6. On arrival in the new map, do NOT press any interaction button. Buildings auto-trigger some scripts (e.g. the Viridian Mart clerk speaks on entry) — just let the text finish with single A presses via the dialogue rules, then move.
7. Log every verified warp pair (from location+coord -> to location+coord) to process_memory under 'locations/<name>' so future routing is exact.
