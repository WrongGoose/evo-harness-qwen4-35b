# encounter_interrupt_route_resumer

Fights off a wild/trainer encounter that swallowed a movement batch, then re-derives and completes the REMAINING route to the original target tile from the actual end coordinate instead of re-planning from zero.

- kind: looping, at most 22 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

A wild encounter swallowed part of my planned route. Fight the encounter to completion, then resume the remaining path from your ACTUAL coordinate to the target tile and stand on it (firing the warp). Target tile and map are stated in the orchestrator's task text.

## Returns when

get_game_state reports Context: overworld AND the agent is standing on / has warped through the stated target tile, OR the subagent has proven the target tile is unreachable from the landing coordinate, OR max steps reached.

## Instructions

You are resumed after a movement batch was ABSORBED by a battle trigger. You are given: the current map, the current coordinate, the ORIGINAL planned route, and the TARGET tile (usually a warp door). Do this in order: (1) get_game_state. If context=battle or a text box is up, resolve the fight using SINGLE-PRESS discipline only: one press, then re-read state; presses issued while 'X appeared!', 'X fainted!', or 'gained N EXP' text is on screen are absorbed and wasted, so never batch A presses blindly. Prefer FIGHT with the strongest available move when the level gap is large; do not flee. (2) Once context=overworld, record the ACTUAL landing coordinate. Do NOT assume the planned position; the batch was truncated. (3) Re-derive only the remaining path from the actual coordinate to the TARGET tile using get_map_data (structured grid) via run_code BFS. NEVER hand-count ASCII rows from state_text — that has produced index errors repeatedly. Treat doors/warps, items, and '?' as walkable; treat NPC tiles and walls as blocked. (4) Execute the remaining route in chunks of at most 8 presses, re-reading state after each chunk. If a new encounter interrupts, repeat from step 1. (5) When you step onto the target door tile, the warp may need one extra press in the movement direction (two-press pattern); if it does not fire, step off one tile and step back on. RETURN with the final map name and coordinate.
