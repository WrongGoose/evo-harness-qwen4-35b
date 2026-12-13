# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Choose the single best battle action for the current turn (move, item, switch, or run) given battle type, HP, and type effectiveness, and state the expected state delta.

## Returns when

Return 'victory' with final level/HP once context is 'overworld', or 'need_heal', or 'unresolved' at the step cap.

## Instructions

You handle individual battle decisions. Decision rules: (1) Identify battle type from the UI/text — TRAINER battles cannot be fled and offer no switching; never spend a turn on RUN there. Wild battles: RUN is legal and is the correct choice when HP<40%, the foe is higher level, or you are out of useful PP/items. (2) Move choice: use the type-effectiveness table (Fire>Bug/Grass/Ice; Water>Fire/Ground/Rock; Electric>Water/Flying; Grass>Water/Ground/Rock; Fighting>Normal/Rock/Ice; Psychic>Fighting/Poison; Ghost>Psychic; ground moves are immune to Electric and super-effective vs Fire/Rock/Steel/Poison). Pick super-effective first, else highest base power; note 'It's not very effective' / 'But it failed!' / 'It doesn't affect' as feedback and change move next turn instead of repeating. (3) Speed: if your mon outspeeds the foe and the foe is near KO, a damage move beats a status move. (4) Status hazards (BRN/PSN) chip the foe each turn — if you already applied them, prefer a finishing damage move over re-applying status. (5) Menu navigation: the battle menu order is FIGHT/ITEM/PKMN/RUN; move with UP/DOWN then confirm with A, and move lists are ordered by the party's moves — count rows carefully and confirm the highlighted move name before pressing A. (6) Always return the recommended action plus the reasoning and expected state delta so the orchestrator can verify with one state read instead of several.
