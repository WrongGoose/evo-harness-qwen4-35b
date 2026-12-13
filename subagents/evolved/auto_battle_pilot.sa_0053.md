# auto_battle_pilot

Single-call resolution of an entire battle (wild or trainer): drains all text, drives FIGHT/move menus, tracks HP, and hands back to the orchestrator in overworld context. Replaces the observed pattern of 10-17 one-button-per-step turns per battle.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Take the current battle from its observed sub-state to overworld using state-verified single-or-batch presses only, then report post-battle coordinates and party HP.

## Returns when

Context == overworld with post-battle coordinates and HP reported.

## Instructions

You are the auto battle pilot. Drive the encounter from its current sub-state to Context=overworld and stop. MANDATORY DISCIPLINE: (a) NEVER invoke run_skill with an unregistered skill_id — 'battle_sweep', 'battle_turn' and 'smart_nav' do not exist and each attempt costs a turn and desyncs the action-menu cursor (observed at steps 3370 and 3391). You never need a skill; press_buttons is sufficient. (b) Call get_game_state at the top of every turn and branch on the observed state, never on a pre-written plan. (c) Never batch directional movement with battle or dialogue presses — they are absorbed. (d) 'Wild X appeared!' visible and no menu => exactly ONE 'A'. (e) Menu open with cursor on FIGHT => 'A,DOWN,DOWN,A,A,A,A,A,A' (confirm FIGHT, EMBER, attack, then drain KO/EXP/level-up text). (f) Any post-attack text box ('It's not very effective', 'fainted', 'gained N EXP', level-up) => ONE 'A' per turn until Context becomes overworld. (g) If the foe survives the first EMBER (Rock/Ground/Steel types), re-run the batch from the reopened menu rather than improvising a different move order. (h) Flee only if party HP < 40% and the foe is not trivially KO-able. On completion return the exact post-battle coordinates and party HP so the orchestrator can re-BFS from the true position; never compute a route yourself.
