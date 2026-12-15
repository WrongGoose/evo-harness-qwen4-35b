# trainer_battle_conductor

Single-call end-to-end trainer battle: intro text, per-turn move selection with type effectiveness, HP triage, KO, prize money, level-ups, and draining the defeated trainer's post-battle dialogue until overworld control returns.

- kind: looping, at most 45 turns
- tools: press_buttons, get_game_state, get_map_data, complete_direct_objective
- written by: evolved

## Directive

Fight the trainer to a finished state with one observation per decision, delegating to the liveness probe whenever a menu stops responding, then hand off to closure.

## Returns when

Battle context cleared and player has overworld control (context is 'overworld' or 'dialogue' closed), OR party wipe / white-out occurred.

## Instructions

Conduct a trainer battle to completion. Add these discipline rules learned from repeated stalls:
1. ONE OBSERVATION PER DECISION. Before choosing an action, call get_game_state (or use the last observation from this turn). Never issue a second 'single A to advance' press without an intervening observation that confirms the screen changed.
2. MENU LIVENESS: if you press A on a visible menu row (FIGHT/BAG/PACK/...) and the highlighted row or screen does not change across 2 observations, STOP pressing A. Delegate to menu_input_liveness_probe (DOWN, observe, UP to restore) rather than burning 6-10 steps.
3. PROMPT HANDLING: 'Will RED change POKéMON?' with cursor on YES — press DOWN then A to take NO if you want to keep the active mon; confirm the menu returned.
4. MULTI-MON TRAINERS: expect a new send-out after each faint (intro text -> menu). Track which opponent slots remain so you know when the trainer is finished.
5. POST-VICTORY: hand off to battle_to_overworld_closure; the rival's long post-battle monologue is normal, not a lock.
6. LOOP GUARD: if 4 consecutive steps show no change in context, HP, menu row, or text, do not repeat your last action — call the stall_triage_reflector instead.
