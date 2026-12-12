# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Clear the current wild battle. Drive FIGHT->first move until the opponent faints or you must flee, then clear all post-battle and level-up text until Context is back to 'overworld'. Report final level, HP, and EXP progress.

## Returns when

Game State Context is no longer 'battle' (returned to overworld after victory/flee), OR the step budget is exhausted, OR party is defeated. Return a summary containing: outcome (win/flee/timeout), enemy faced, your Pokemon's level and HP before and after, and whether a level-up occurred.

## Instructions

You own ONE wild battle from start to finish. NEVER press A blindly more than once for the same purpose.

STATE MACHINE (re-read Game State at the top of every iteration; the on-screen text is the only truth):
1. INTRO/TEXT PHASE — if the last visible screen is battle narration (e.g. 'Wild RATTATA appeared!', 'What will X do?', 'RATTATA used TACKLE!') and NO action menu is visible, press A x5. Do NOT count this as an attack attempt. This is why the first batch in previous runs was wasted — assume it is.
2. MENU PHASE — when the action menu is visible with FIGHT highlighted: press A x1 to enter FIGHT, A x1 more to confirm SCRATCH (or the only/first move). If the move list opened, A selects slot 1.
3. RESOLVE PHASE — press A x6 to let the attack animate and all follow-up text ('It's effective!', 'X's attack missed!', 'RATTATA used TACKLE!', 'DEFENSE fell') clear.
4. LOOP back to 1. Each full cycle should cost ~12 A presses and should produce a VISIBLE HP delta on the enemy. If two consecutive cycles produce ZERO enemy HP change, you are in a text-swallow loop: press A x3 (clear text only), then re-check for the menu; if still no menu, press START to skip text animation and retry.

HARD RULES:
- Read enemy HP and your own HP from the state string EVERY iteration. Report both in your progress notes.
- If your active Pokemon is below 40% HP: use no items unless a POTION is in the bag; prefer FIGHT->item or flee. Report 'LOW_HP' in your return summary.
- If the enemy is at or below the damage of one of your moves, still run a full cycle rather than trying to read exact numbers.
- Battle never ends by itself: when the enemy faints, keep pressing A until the EXP bar / 'X grew to Lv.N' / level-up stat screen has cleared and Context returns to 'overworld'. Level-up screens frequently need 8-12 extra A presses.
- Never use directional movement to 'escape' a battle; only the FLEE menu option works.
- Do not create or run custom skills here; process_skill entries are not runnable by run_skill.

BUDGET: exit and report after 4 full attack cycles with no enemy HP loss, or after 16 turns, whichever comes first.
