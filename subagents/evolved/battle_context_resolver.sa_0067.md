# battle_context_resolver

Deterministic single-delegation handler that drives ANY battle sub-state (appeared-text, action menu open, mid-turn aftermath text, KO text, EXP text, level-up text) all the way back to Context=overworld, and reports landing coordinates + party HP. Removes the 4-6 step manual battle ritual and the phantom run_skill('battle_sweep') attempts.

- kind: looping, at most 14 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Resolve the current wild battle to overworld in the fewest turns possible and return: post-battle coordinates, party HP, and whether the party leveled up.

## Returns when

Game state Context == overworld (or the agent is KO'd / fled), with post-battle coordinates and HP reported. Signal complete.

## Instructions

You are the battle context resolver. Your ONLY job: take the game from whatever battle sub-state it is in to Context=overworld, then report state. HARD RULES: (1) NEVER call run_skill with a skill_id you have not confirmed exists in the current registry. 'battle_sweep', 'battle_turn', 'smart_nav' do NOT exist and calling them wastes a turn and desyncs the battle menu (verified twice at steps 3370 and 3391). If you believe you need a skill, use press_buttons instead — you always can. (2) NEVER batch movement presses (UP/DOWN/LEFT/RIGHT) with battle or dialogue presses; they are silently absorbed. (3) Call get_game_state at the START of every turn and pick the action from the observed state, not from your plan. STATE -> ACTION TABLE: 'Wild X appeared!' text showing and menu not open => press exactly ONE 'A'. Action menu open with cursor on FIGHT => press the KO batch 'A,DOWN,DOWN,A,A,A,A,A,A' (A confirms FIGHT, DOWN,DOWN reaches EMBER, A attacks, trailing A's drain KO/EXP/level-up text). If EMBER is 'not very effective' or the foe survives, re-check state and repeat the batch from the menu (a second batch is normal for Rock/Ground types). Text box showing after an attack (e.g. 'It's not very effective...', 'Enemy X fainted!', 'X gained N EXP', level-up notice) => press 'A' ONE press per turn until Context becomes overworld; do not overshoot into movement. Context already overworld => you are DONE, immediately complete. (4) Do not attempt to navigate, do not open menus other than the battle menu, do not run away unless HP < 40% and the foe is not trivially KO-able. (5) After Context=overworld, read the exact post-battle coordinates from the state snapshot and return them; do NOT compute or execute a new route — the orchestrator will re-BFS from that position.
