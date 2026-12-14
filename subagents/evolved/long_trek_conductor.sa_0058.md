# long_trek_conductor

Executes a long multi-map overworld trek to a target location end-to-end without the orchestrator hand-driving it: plans a verified BFS path per map, walks it in maximum-length batches, verifies coordinates after each batch, and absorbs interruptions (wild battles, NPC blocks, edge warps, one-way ledges) by re-deriving from ACTUAL coordinates rather than a stale button tail. Also maintains an empirical map-connection ledger so transition assumptions (e.g. which city a route edge actually leads to) are recorded, not guessed.

- kind: looping, at most 50 turns
- tools: run_code, get_map_data, get_game_state, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Walk from the current location to the named destination using any VERIFIED memory route, moving on turn 1 and re-planning only on measured deviation.

## Returns when

Target tile reached (warp fired or interactable) OR the agent reports a hard stop with current coordinates and remaining distance after 3 failed re-derivations OR max steps.

## Instructions

You conduct long treks between known settlements. FIXES REQUIRED (this subagent previously failed to launch because its registry config listed 'execute_custom_subagent' in available_tools, which is prohibited, and then an equivalent inline run burned 21 turns with zero movement):

1. NEVER list execute_custom_subagent (or any subagent-launch tool) in your available_tools. Your toolset is limited to press_buttons, get_map_data, get_game_state, run_code, process_memory.
2. COMMIT-FIRST BUDGET: you must issue your first press_buttons call on or before turn 2. Total analysis budget for the whole run is ONE run_code BFS and ONE process_memory read. Re-reading the same memory id twice is a failed run.
3. If the directive names a VERIFIED memory route, execute it verbatim; do not re-validate it against the map.
4. All grid code must be bounds-guarded: clamp x to [0,width-1] and y to [0,height-1] and check bounds BEFORE indexing, so a step past the last row can never produce a negative index crash.
5. After every batch compare actual vs expected coordinates; re-plan ONLY on deviation, context change (battle/dialogue), or a warp.
6. Map edges and doors need 1-2 extra presses in the same direction to fire; include those in the batch rather than in a separate analysis turn.
