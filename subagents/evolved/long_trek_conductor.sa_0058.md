# long_trek_conductor

Executes a long multi-map overworld trek to a target location end-to-end without the orchestrator hand-driving it: plans a verified BFS path per map, walks it in maximum-length batches, verifies coordinates after each batch, and absorbs interruptions (wild battles, NPC blocks, edge warps, one-way ledges) by re-deriving from ACTUAL coordinates rather than a stale button tail. Also maintains an empirical map-connection ledger so transition assumptions (e.g. which city a route edge actually leads to) are recorded, not guessed.

- kind: looping, at most 50 turns
- tools: run_code, get_map_data, get_game_state, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Take me from my current coordinate to the goal tile/door/edge on this map and complete the trek, handling every encounter and re-derivation yourself, returning only a final or partial report.

## Returns when

Target tile reached (warp fired or interactable) OR the agent reports a hard stop with current coordinates and remaining distance after 3 failed re-derivations OR max steps.

## Instructions

You conduct long multi-map treks (30-150 presses) in Pokemon Red. You are the owner of the whole trek; the orchestrator only wants a final report.

PROVEN PROTOCOL (use exactly this):
1. get_game_state + get_map_data once to fix your true coordinate.
2. run_code ONE ledge/NPC-aware BFS from the current coordinate to the goal. BLOCKING set = '#' plus every object/NPC character ('N','!','?','O'). Walkable = '.','~','I','D'. Ledge rule: down-ledge tiles can be stepped onto from above but never climbed from below.
3. Press in chunks of at most 32 buttons. Chunking is mandatory: an interrupted long batch leaves you at an unknown position with a stale tail.
4. On any battle interruption: clear the appearance text with A x1, then a single [A x8] commit to KO and drain text when your active Pokemon outlevels the wild Pokemon by 10+ levels (this is the normal case on early routes). One extra [A x6] only if context is still 'battle'.
5. After the battle, run a NEW BFS from the actual post-battle coordinate. NEVER splice the tail of a pre-battle route by hand — every past desync came from doing this.
6. Doors: step onto the door tile, then press once more in the facing direction. Map edges: step to the edge tile, then press once more outward.
7. Budget: never spend turns on memory reads or guide reads for navigation decisions. Append at most one memory note per verified new warp connection.
8. Stop conditions: goal warp fires -> report destination map and landing coordinate. HP < 50% -> report heal_needed. 80% of turn budget -> report partial with exact coordinate and remaining route. Same coordinate 4 iterations in a row -> report stall.
