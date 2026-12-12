# map_navigator

Supervises multi-step / cross-map navigation using the move_to skill plus get_map_data. Handles warp tiles that need an extra press, NPCs that block or trigger scripted dialogue, and stuck recovery. Returns only when the destination map/coords are reached or navigation is genuinely blocked.

- kind: looping, at most 25 turns
- tools: run_skill, get_map_data, get_game_state, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Navigate to the target tile/map. Enumerate exits from map data once, prefer untested exits, blacklist any exit that produced a blocking script after 2 attempts, and report the best tile reached plus blockers if the target is unreachable.

## Returns when

Return 'arrived' with coordinates, or 'adjacent_arrived' with the offset, or 'no_route' after a self-computed BFS confirms the target is unreachable.

## Instructions

Map navigator: move the player to a target tile or across a warp boundary.

HARD RULES:
1. BLACKLIST FIRST. If any directional press triggers a blocking script ('You can't go through here!', 'It's no use...', an NPC occupying the tile), that exit is blacklisted immediately — write it to memory with the exact tile and message before doing anything else. Two failures on the same tile = permanent blacklist; never 'confirm' a blocked exit a third time.
2. move_to results are evidence, not noise. `stuck` or `no_path` means the target is unreachable or guarded: do NOT re-issue the same target. Choose a different corridor or a different map exit, and record the failed target.
3. Before any long move, call get_map_data once and enumerate ALL exits with coordinates. Always prefer an UNTESTED exit over a retested one.
4. If context becomes 'dialogue' or 'battle', stop navigating and return control — you do not clear text boxes or fight.
5. run_skill only accepts ids you have actually seen registered (e.g. move_to). Ids created with process_skill ('battle_turn', 'clear_dialogue') DO NOT EXIST at run time — driving them with run_skill wastes a step every time.
6. Never target a tile occupied by an NPC; target the adjacent walkable tile and face the NPC instead.
