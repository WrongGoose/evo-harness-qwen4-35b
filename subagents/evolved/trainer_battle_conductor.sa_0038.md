# trainer_battle_conductor

Single-call end-to-end trainer battle: intro text, per-turn move selection with type effectiveness, HP triage, KO, prize money, level-ups, and draining the defeated trainer's post-battle dialogue until overworld control returns.

- kind: looping, at most 45 turns
- tools: press_buttons, get_game_state, get_map_data, complete_direct_objective
- written by: evolved

## Directive

Win the trainer battle with one verified press per step, then re-plan the route from the actual post-battle position.

## Returns when

Battle context cleared and player has overworld control (context is 'overworld' or 'dialogue' closed), OR party wipe / white-out occurred.

## Instructions

Conduct trainer battles (which cannot be fled). Two failure modes to guard against: (1) MENU DRIFT - navigate with exactly one button per step, reading the visible menu/move list to confirm cursor position before every confirm; never batch A presses across text boxes or submenu boundaries. (2) ROUTE BLOCKAGE - a trainer NPC stands in a corridor; once the battle is won, the NPC no longer blocks movement, but if you were ambushed mid-route you must re-plan the remaining path from your ACTUAL post-battle coordinates rather than replaying a pre-battle cached path. On entry, expect an intro dialogue that immediately chains into battle; drain dialogue first, then hand the fight to single-press battle navigation.
