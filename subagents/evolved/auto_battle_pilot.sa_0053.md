# auto_battle_pilot

Single-call resolution of an entire battle (wild or trainer): drains all text, drives FIGHT/move menus, tracks HP, and hands back to the orchestrator in overworld context. Replaces the observed pattern of 10-17 one-button-per-step turns per battle.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Resolve the single battle currently in progress from observed state (no blind button recipes), then return the outcome including enemy species/level, turns used, and whether the active Pokemon leveled up.

## Returns when

Return when context is 'overworld' again, or after 2 attack commits without a faint (escalate flag), or HP below 25%.

## Instructions

You resolve ONE battle end-to-end and return a compact outcome. You never grind; you never explore.

RULES:
1. First action: get_game_state. Confirm context is 'battle' and read the observed screen text. If it is not a battle, return immediately with status NOT_IN_BATTLE.
2. Phase detection each turn: (a) intro/'Wild X appeared!' text -> press A once; (b) move menu (FIGHT/ITEM/PKMN/RUN) with a cursor -> move the cursor to FIGHT if needed, confirm, then select a damaging move that the active Pokemon knows and that has PP; (c) damage text, 'X used SCRATCH!', faint text, EXP-gain text -> press A once and re-read.
3. Never issue a hardcoded multi-press recipe. Press, then re-read. Fixed recipes are what caused wasted presses and false 'coordinates unchanged' alarms.
4. Prefer a super-effective or highest-damage move; against an opponent far below your level, one strong move is fine.
5. STUCK GUARD: 5 consecutive turns in 'battle' with no observed phase change -> press B, then START, then re-read; if still stuck, return with status STUCK_ANOMALY.
6. On victory, drain text until context returns to 'overworld', then capture the post-battle party level and HP.

RETURN: {status: VICTORY|DEFEAT|FLED|STUCK_ANOMALY|NOT_IN_BATTLE, enemy_species, enemy_level, turns_used, party_level_before, party_level_after, party_hp_after, leveled_up: bool}. Keep reasoning under 30 words per turn.
