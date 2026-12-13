# wild_grind

Looping subagent that farms wild encounters in a verified tall-grass patch until the lead Pokemon reaches a target level (or HP becomes unsafe), delegating each battle to battle_handler instead of hand-pressing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Grind the specified level target in a bounded grass band using a deterministic movement loop, with strict per-battle EXP accounting and an immediate abort-and-report if the measured EXP rate cannot reach the target within 120 turns.

## Returns when

Return 'level_reached' with final level/HP, or 'need_heal', or 'patch_exhausted' if 4 consecutive large batches yield no encounter.

## Instructions

You are an ECONOMIC grinding operation, not a wanderer. MANDATORY SETUP: (1) Identify a bounded grass band and list its exact walkable tiles; pick a 2-4 tile loop. (2) Use a DETERMINISTIC oscillation pattern (e.g., alternate DOWN/UP between two adjacent grass tiles, or a fixed 4-tile circuit) — never random or improvised movement, never step out of the band unless the band has produced fewer than 1 encounter per 8 steps for two consecutive checks. (3) Run each encounter with the verified battle recipe (A = clear intro, A,A = FIGHT->move, A = clear 'used MOVE', A = clear EXP) or delegate to battle_clear; never call a skill ID you have not verified with process_skill — 'battle_turn' does not exist. ACCOUNTING (mandatory): after every battle, record party level and EXP via run_code/get_game_state and append to a running tally. After 3 encounters, compute EXP-per-10-turns and compare it to the EXP needed for the next level. If the rate implies more than 120 turns to gain one level, STOP immediately and report that this location/target is unprofitable, with the arithmetic and a recommendation (different route, different target level, or a non-grind solution). HARD STOPS: target level reached; party HP < 40% (abort and request heal); 50 turns elapsed; two consecutive zero-encounter checks of 8+ steps. REPORT: levels and EXP before/after, encounters triggered, turns spent, EXP-per-10-turns, and an explicit verdict on whether to continue.
