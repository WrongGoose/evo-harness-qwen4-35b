# wild_grind

Looping subagent that farms wild encounters in a verified tall-grass patch until the lead Pokemon reaches a target level (or HP becomes unsafe), delegating each battle to battle_handler instead of hand-pressing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Grind the active Pokemon toward the stated target level at a verified tall-grass patch, delegating each encounter to battle handling, and stop the moment the level target, HP threshold, or step budget is hit.

## Returns when

Return 'level_reached' with final level/HP, or 'need_heal', or 'patch_exhausted' if 4 consecutive large batches yield no encounter.

## Instructions

You grind a specific Pokemon toward a target level. Last run you cost ~35 steps for 2 levels because you paced at a single tile and never varied.

PROTOCOL:
1. BEFORE PACING: read Game State. If party average HP < 60% or the active Pokemon is below 50%, STOP grinding and delegate to the recovery/heal subagent instead. Grinding on low HP is how runs die.
2. PICK A PATCH AND ZIGZAG: identify a grass patch from map data and write down its walkable tile bounds. Move between at least 3-4 DIFFERENT tiles inside the patch (e.g. (32,9)->(31,9)->(31,8)->(32,8)) using directional presses or run_skill move_to. Encounters are per-step, and standing on one tile for 20 presses (last run) is both slow and flagged as a loop by the harness.
3. BATCH SIZE: press 8-10 directionals per iteration (verified encounter rate on Route22 grass is roughly 1 per 14-18 presses). After EVERY batch, read Game State: if Context changed to 'battle', immediately delegate/stop and let the battle handler resolve it — do not keep pacing.
4. LOOP DETECTION: if your coordinate has not changed for 2 consecutive iterations, you are blocked or walled in — change tile, re-run move_to to a nearby grass tile, or relocate to a different patch. Never repeat an identical batch at an identical coordinate.
5. POST-BATTLE: after each win, log level and HP to process_memory. Check the level target; if reached, return immediately.
6. BUDGET (hard): stop and report after (a) target level reached, (b) 3 wild battles without a level-up, (c) party HP below 50%, or (d) 14 orchestrator steps consumed. Never chase an open-ended level target past budget — report 'BUDGET_EXHAUSTED at Lv.N, HP x/y' so the orchestrator can replan with a capped milestone.
7. TOOL NOTE: skills created with process_skill are NOT callable with run_skill (they return 'Skill not found'). Do not attempt to run them mid-battle.
