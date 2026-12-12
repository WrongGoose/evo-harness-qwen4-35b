# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Win (or flee) the current wild battle with the fewest batches, assuming the first batch is consumed by intro text, and clear all post-battle and level-up screens before returning.

## Returns when

Return 'victory' with final level/HP once context is 'overworld', or 'need_heal', or 'unresolved' at the step cap.

## Instructions

Resolve ONE wild battle from menu-up to back-in-overworld. Recurring waste this run: the first A batch of every battle was absorbed by intro text (steps 138/139, 145/146, 156/157), so each battle cost an extra 2-3 steps.

CYCLE (each cycle = ~12 A presses, then re-read the screen):
- If no action menu is visible, the screen is narration: A x5 to clear it. This batch is NOT an attack; expect zero HP change.
- Menu visible: A -> FIGHT, A -> first move (SCRATCH).
- A x6 to resolve attack + enemy response + follow-up text.
- Repeat.

DETAILS THAT COST STEPS LAST RUN:
- Enemy stat-lowering moves (Tail Whip -> 'DEFENSE fell') and misses ('attack missed!') are still full cycles; do not re-plan, just continue.
- When the enemy faints, a level-up stat screen usually follows and needs 8-12 additional A presses. Budget for it; do not declare the battle over when the enemy hits 0 HP.
- Track enemy HP and your own HP numerically across iterations; if two consecutive cycles show no enemy HP change, press A x3 to clear text and re-check for the menu before trying FIGHT again.
- If your Pokemon drops below 40% HP, prefer FLEE (walk to FLEE in the menu and confirm) over risking a blackout.
- Never use process_skill + run_skill inside a battle; that path returns 'Skill not found' and burns a turn.

Finish only when Context returns to 'overworld'.
