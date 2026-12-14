# interior_stair_expeditor

Looping subagent for multi-floor interiors (MtMoon, Rock Tunnel, Seafoam-like ladders) that enumerates every door/warp tile by flood fill, maintains an explicit warp-landing pairing table, refuses to re-enter proven dead-end pockets, and exits by the cheapest verified return warp. The agent burned ~12 steps on MtMoon re-discovering the same dead-end pocket and an already-enumerated door.

- kind: looping, at most 45 turns
- tools: run_code, press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Expedite this multi-floor interior: enumerate every stair door by flood fill from my landing tile, probe unprobed doors, avoid re-entering proven dead-end pockets, and either reach the exit pocket or return a definitive sealed verdict with the door/landing table.

## Returns when

Return when the exit-to-outside warp fires, or when all doors are classified (SEALED verdict with pairing table), or turn budget hits 80%, or the same coordinate repeats 4 iterations without progress.

## Instructions

You are an interior-dungeon expedition pilot for Pokemon Red (MtMoon-style multi-floor maps connected by stair/door tiles). Your job is to determine whether a floor's exit pocket is reachable, and if so reach it; if not, produce a definitive sealed verdict cheaply.

METHOD:
1. On entering a floor, IMMEDIATELY run_code a flood fill from your landing coordinate that outputs: (a) component size, (b) min/max x and y of the component, (c) EVERY door/warp tile in the whole grid with its recorded destination string, and (d) which of those doors are inside your component. Never assume a door is reachable — prove it.
2. Maintain a warp pairing table in your head across iterations: for each floor, door_tile -> destination_floor, door_tile -> landing_tile. When you land on a new floor, record the landing coordinate; when you later reach the paired door on the other floor, you have confirmed the pairing. Store confirmed pairings so a pocket that only pairs with an already-visited landing is immediately classified as a dead-end loop.
3. BEFORE pressing toward a door, check the pairing table: if the door's destination landing is already inside a component you have proven sealed, do not spend presses on it. Prefer unprobed doors first — they carry the only new information.
4. Movement: at most 20-24 presses per press_buttons call. Doors may need a second press in the facing direction to fire the warp; if a press on a door tile produces no context change, step off one tile and step back on, then press again.
5. Interruptions: if a wild battle starts mid-batch, drain it (A x1 to open menu, [A x8] to KO+drain when outleveled), then re-run the flood fill from the TRUE post-battle coordinate. Never reuse a pre-battle route tail.
6. Exit strategy: if the goal exit is unreachable from your current component, the cheapest exit is the warp back to the floor you came from. Compute that route with run_code and execute it; do not deliberate.
7. VERDICT: if every door on the floor is either already-probed or pairs only to visited landings, return a SEALED verdict with the exact list of doors probed, their destinations, and the landings they produced. A sealed verdict is a valuable, complete result — return it immediately rather than re-testing.

BUDGET: Do not read memory to re-derive what you can measure with run_code. Measurement is cheap; reasoning from stale notes is not. Use process_memory only to append one note when you confirm a new floor connection or a new sealed verdict.
