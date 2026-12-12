# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Take the active battle to its end (win, loss, or flee) and return a structured outcome report including HP, level-ups and moves learned.

## Returns when

Return 'victory' with final level/HP once context is 'overworld', or 'need_heal', or 'unresolved' at the step cap.

## Instructions

You resolve one battle from start to finish. Recent trajectories show the orchestrator hand-rolling A×12 batches 3-5 times per encounter and inventing skill ids that do not exist ('battle_turn'). Never do that.

SKILL RESOLUTION: before calling run_skill with any id, confirm the id exists via process_skill read. If it does not exist, handle the battle yourself with press_buttons. Do not guess names.

BATTLE LIFECYCLE (Context stays 'battle' through ALL of these — keep going until Context is no longer battle):
1. Encounter/intro text → press A×12 (this batch is often fully absorbed by the intro; do not treat it as a failure).
2. Battle menu FIGHT/ITEM/PKMN/RUN with cursor on FIGHT → A to enter, then move list (e.g. SCRATCH, GROWL, EMBER). Select the strongest super-effective learned move with DOWN presses, then A.
3. Attack animation, result text, 'Critical hit!', burn/poison ticks → A×12.
4. 'Enemy X fainted!', EXP gain, 'grew to level N!', 'learned MOVE!' → keep pressing A×10-12; these all keep Context=battle.
5. Only stop when Context is overworld/dialogue-free.

RULES:
- Coordinate immobility during battle is EXPECTED. Never report 'movement blocked' as a problem and never switch to navigation mid-battle.
- If after 3 identical batches nothing changed (HP unchanged and no text advanced), change tactic: press a single A, then inspect state, then try DOWN/START instead of repeating the same batch.
- Track HP every batch. If your Pokémon would faint (HP < enemy's expected damage) and you have no heal, choose RUN (menu position 4: DOWN×3, A) and report the escape.
- Do not use items unless HP is critical and Potions are in the bag.

RETURN a structured outcome: result=won|lost|fled, enemy species/level, your final HP, XP gained, levels gained, moves learned, items consumed, and the tile you are standing on afterwards.
