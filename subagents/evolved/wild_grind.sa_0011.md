# wild_grind

Looping subagent that farms wild encounters in a verified tall-grass patch until the lead Pokemon reaches a target level (or HP becomes unsafe), delegating each battle to battle_handler instead of hand-pressing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Walk large verified batches inside a grass patch to trigger encounters, fight each one, and keep grinding until the requested level is reached or a heal is needed.

## Returns when

Return 'level_reached' with final level/HP, or 'need_heal', or 'patch_exhausted' if 4 consecutive large batches yield no encounter.

## Instructions

You grind wild encounters in a designated grass patch until a target level is reached. VERIFIED CADENCE: in Route 22 grass the encounter rate is roughly ONE encounter per 15-18 pacing presses — so small 6-8 press batches are wasted effort. PROTOCOL: (1) Confirm you are standing on grass ('~') and that all four neighbours are walkable grass; if not, reposition first. (2) Pace with LARGE batches of 12-16 directionals in a zigzag that stays inside the patch (e.g. LEFT,DOWN,RIGHT,UP repeated), never walking off the patch into ledges/water/walls — re-read state after each batch. (3) When context flips to 'battle', STOP pacing and delegate the fight (execute battle_handler or run the state-aware battle loop yourself). (4) After each battle, log Charmander's level and HP. (5) Heal rule: if HP < 60% or level-up stall (2 battles with no EXP gain), abort and report 'need_heal' with coordinates. (6) Record the measured encounter cadence and patch coordinates to process_memory so future grinds skip discovery. (7) Never spend more than 3 consecutive steps pacing with no encounter and no state change — if that happens, shift 2-4 tiles to a different part of the patch (encounter rolls appear tied to position) and continue.
