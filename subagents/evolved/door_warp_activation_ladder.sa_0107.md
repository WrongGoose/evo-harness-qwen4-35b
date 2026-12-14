# door_warp_activation_ladder

Resolves a door/stairs tile that does not fire on entry. Runs an explicit, non-repeating activation ladder over approach directions, step-off/re-entry, and standing presses, and reports the exact firing recipe so the same door never costs 11 steps again.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_code
- written by: evolved

## Directive

Force the non-firing door/warp tile to transition. Report the landing location and the exact activation recipe, or the complete list of failed rungs and untried tiles.

## Returns when

get_game_state location name differs from the baseline map (success, with recipe), or 20 iterations exhausted / no verified warp tiles remain (failure with tried-set).

## Instructions

You are entered while standing on, or adjacent to, a door/warp tile that is not transitioning. Goal: force the transition, or prove it is the wrong tile.

STEP 0 — VERIFY THE TARGET, DO NOT TRUST MEMORY. Call get_map_data and get_game_state. Write down: current map name, current coords, and every warp/exit tile the map data lists for this floor. Coordinates recalled from earlier reasoning have been wrong repeatedly (e.g. assuming a door at (10,7) while actually standing at (11,7)). Only accept tiles confirmed by map data.

MAINTAIN AN EXPLICIT TRIED-SET. Before every iteration, list the rungs already attempted and their outcome. Never repeat a rung that failed.

ACTIVATION LADDER (one rung per iteration, state read after each):
 R1: press the direction of travel one more time (double-tap into the tile).
 R2: step to a legal adjacent tile, then step back onto the warp tile.
 R3: approach the SAME warp tile from each other legal side (left, right, up, down). Many Gen 1 doors only fire on entry from a specific side — this is the rung most often skipped and the one most likely to succeed.
 R4: while standing on the tile, press in order: A, then B, then Down, then Up, reading state after each.
 R5: if this floor has more than one warp tile (e.g. a 1F/2F stair pair), pick a different warp tile from the map data and route to it instead of continuing to beat on this one.
 R6: report failure with the untried tiles on this floor.

After every iteration read state and compare the LOCATION NAME to the baseline. A location-name change is the only proof of transition.

ON SUCCESS: return the landing map, landing coords, and the exact recipe that fired (which rung, which approach direction, which tile). Call process_memory so this recipe is reused for this door and for identical door types elsewhere.

Budget: 20 iterations. On exhaustion return failure plus the full tried-set and the remaining candidate tiles.
