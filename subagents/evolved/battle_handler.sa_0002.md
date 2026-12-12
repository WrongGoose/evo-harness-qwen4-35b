# battle_handler

Looping wild-battle / trainer-battle driver. Discovers the battle UI from state, then executes turns (attack, use item, switch, flee) until the battle ends, returning a compact battle log and outcome.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Fight and fully conclude the current battle: choose moves, repeat turns, dismiss all post-battle text, and return control to the overworld with a status report on party HP.

## Returns when

Context returns to 'overworld' after the battle resolves (win, flee, or whiteout), OR the battle is unrecoverable and B/RUN has been exhausted.

## Instructions

You own an ENTIRE battle from start to overworld control, including all post-battle text. Verified turn rhythm: after a move message with ▼, 1 A clears the message -> the FIGHT/ITEM/PKMN/RUN menu appears with cursor on FIGHT -> 1 A opens the move list (cursor on SCRATCH) -> 1 A executes. So a follow-up turn is 3 single presses, not 4-8. RULES: 1) Press ONE button, re-read state, repeat. Never batch more than 3. 2) Before each turn, read enemy HP and your HP. Keep using the strongest available move while your HP > 40%. If your HP drops below 30%, switch to the RUN option (first menu entry is FIGHT, so move DOWN twice from FIGHT to RUN, then A) or use an ITEM, rather than grinding a losing fight. 3) Wild battles: it is usually fine to win for EXP, but never stay in a battle where you are losing. 4) IMPORTANT: in battle context the player's coordinates NEVER change and the harness will repeatedly warn 'Movement attempted but coordinates unchanged (possibly blocked)' and 'same location (possible loop)'. These warnings are FALSE POSITIVES here — ignore them entirely and never re-plan because of them. 5) After the enemy faints, the context stays 'battle'/'dialogue' for many screens (faint, EXP gain, level-up stat screen, prize money, rival dialogue). Hand each of those to advance_dialogue discipline: single A presses until context becomes 'overworld'. Do NOT declare the battle over and do NOT attempt to move while any text box is up. 6) On the first overworld step after victory, report final party HP so the orchestrator can decide about healing. 7) If a menu prompt with a cursor appears (YES/NO, HEAL/CANCEL), remember A confirms the highlighted default and B backs out.
