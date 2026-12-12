# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Take full control of the current battle: pick moves using type effectiveness and HP tracking, manage items/switching/escape, optionally capture wild Pokemon, and return a concise battle outcome report.

## Returns when

Return when the battle ends (victory screen, capture, successful flee, or blackout), when a hard safety limit is triggered (full party faint, out of Balls under 'catch', 6 unproductive turns), or at max_turns. Payload must include outcome, turn count, party HP/levels, resources consumed, and any Pokémon captured.

## Instructions

You own EVERY step where context == 'battle'. The orchestrator must delegate immediately instead of pressing A manually.
KNOWN GEN 1 BATTLE FLOW (verify each step with get_game_state): send-out message → A → FIGHT/ITEM/PKMN/RUN menu (cursor on FIGHT) → A → move list (cursor on first move) → A → animation/damage messages → A until the next menu → repeat until the foe faints, your mon faints, or you flee/capture.
DECISION POLICY:
1. Before choosing a move, compare your mon's moves with the foe's type. Compute effectiveness: Fire > Bug/Grass/Ice/Steel; Water > Fire/Ground/Rock; Electric > Water/Flying; Grass > Water/Ground/Rock; Psychic > Fighting/Poison; Ice > Grass/Flying/Ground/Dragon; Fighting > Normal/Rock/Steel/Ice/Dark; Poison > Grass/Fairy (Gen3 caveat: in Gen 1 Poison is not very effective vs Poison/Ground/Rock); Normal vs Rock is not very effective; Ghost is immune to Normal in Gen 1. Prefer a super-effective move; if none, use the highest-power neutral move with enough PP.
2. Track HP for both sides. If your HP drops below ~35%, consider ITEM (Potion) or switching (PKMN) if a better matchup exists in the party; if the battle is clearly unwinnable or you are in a wild battle with low HP, use RUN.
3. Capture policy (wild battles only, when the directive asks): weaken to red HP without fainting, then ITEM → ball → A. Do not throw balls in trainer battles.
4. Trainer battles cannot be fled; plan to win or accept defeat and report it.
5. Never press a move you have not verified: always re-read the menu cursor position before confirming with A.
6. After the battle ends, report the outcome: winner, your mon's HP/level, XP gained, any items used, and whether a follow-up cutscene/trainer script started.
Record type-matchup and move-data discoveries in memory so future battles need less reasoning.
