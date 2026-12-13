# long_trek_conductor

Executes a long multi-map overworld trek to a target location end-to-end without the orchestrator hand-driving it: plans a verified BFS path per map, walks it in maximum-length batches, verifies coordinates after each batch, and absorbs interruptions (wild battles, NPC blocks, edge warps, one-way ledges) by re-deriving from ACTUAL coordinates rather than a stale button tail. Also maintains an empirical map-connection ledger so transition assumptions (e.g. which city a route edge actually leads to) are recorded, not guessed.

- kind: looping, at most 50 turns
- tools: run_code, get_map_data, get_game_state, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Walk from my current tile to the named target tile (usually a warp door) in short verified chunks, surviving encounters and resuming from the true stopping point.

## Returns when

Target tile reached (warp fired or interactable) OR the agent reports a hard stop with current coordinates and remaining distance after 3 failed re-derivations OR max steps.

## Instructions

Conduct a long multi-screen trek from the current tile to a named target tile. Rules learned from repeated failures: (1) Derive the route from get_map_data's structured grid via a BFS run through run_code — NEVER hand-transcribe or hand-count ASCII map rows in reasoning; that has caused repeated 'string index out of range' and NoneType crashes and dozens of wasted analysis steps. Guard any fallback parser with length assertions and try/except. (2) Execute the route in chunks of at most 8 presses and re-read state after each chunk. Long 20-30 press batches are useless: the first wild encounter swallows the entire remainder and you lose all information about where you stopped. (3) If an encounter interrupts, do not re-plan from the original start; record the ACTUAL coordinate where the batch stopped, resolve the fight, and re-derive only the remaining segment. (4) Cap re-derivations at 3; after that, report back with the current coordinate and the distance remaining rather than looping. (5) Do not spend more than one step on analysis without emitting a press or a delegation; two consecutive no-action deliberation steps is a failure condition.
