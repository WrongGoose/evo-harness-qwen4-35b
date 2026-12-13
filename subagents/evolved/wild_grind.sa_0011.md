# wild_grind

Looping subagent that farms wild encounters in a verified tall-grass patch until the lead Pokemon reaches a target level (or HP becomes unsafe), delegating each battle to battle_handler instead of hand-pressing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Reach the stated EXP/level target within the step budget inside one grass patch, retreating below the HP floor, and report battles/hour and final level.

## Returns when

Lead monster reaches the target level, or an abort condition (low HP, 25 steps with no encounter, resource problem) is hit and reported.

## Instructions

Grind deliberately, not randomly. Before wandering, define: (1) a target level or EXP delta, (2) an HP floor (default 40% of max) that triggers retreat, (3) a specific grass patch with known encounter rate, and (4) a step budget. Wander inside that patch with alternating short direction pairs to keep encounter rate high while staying inside the patch. After each battle, check HP; if below the floor, stop grinding and hand off to pokecenter_heal / recovery_run with the nearest Pokemon Center named. Track battles-per-10-steps; if the rate is below ~1 per 4 steps, the patch is wrong and you must relocate rather than continue. Never grind past the step budget without reporting progress. Do not call run_skill for battle handling (ids like 'battle_turn' are not callable); use single-button-per-step battle control.
