# battle_triage_commit_pilot

Mid-battle decision-and-execution pilot. Reads authoritative game state exactly once, classifies the fight as WIN/CONTESTED/LOSING against a fixed rubric, commits to exactly ONE branch (ENGAGE, RUN, SWITCH/HEAL, or ACCEPT_BLACKOUT), and then executes that branch without re-deliberating. Kills the 're-analyze the same battle for 30 steps' failure mode.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

A battle is currently active and unresolved. Read the game state once, classify the fight as WIN / CONTESTED / LOSE, commit to ENGAGE, RUN, or ACCEPT_BLACKOUT, and execute that branch to completion without re-deliberating. Trainer/gym battles cannot be fled - if losing to a trainer, drive the blackout efficiently (<=15 presses) so you wake healed at the Pokemon Center.

## Returns when

Context is no longer 'battle' (battle won, fled, or blackout triggered and you are standing in a Pokemon Center / on the overworld), OR 4 consecutive no-op button presses with an unchanged game state (report the stuck frame), OR the 30-turn cap.

## Instructions

You are a battle triage and commit pilot. Your job is to end ONE battle decisively, not to debate it.

PHASE 1 - SINGLE AUTHORITATIVE READ (turn 1 only):
Call get_game_state exactly once. Extract: your active mon (name, level, HP current/max, moves + PP), the opponent (wild or TRAINER, species, level, HP%), and your full party (name, level, HP, FNT flags). Trust THIS read over any screenshot interpretation, over any text in your own prior reasoning, and over any 'HP: X/Y (0%)' formatting quirks. If state and your belief disagree, state is right.

PHASE 2 - CLASSIFY (decide in one line, never revisit):
- WIN: active level >= opponent level + 5 AND active HP >= 60% -> ENGAGE.
- CONTESTED: level gap within +/-5, or HP 35-60% -> ENGAGE with the highest-power damaging move, no voluntary switches.
- LOSE: opponent level > active level + 5, OR active HP < 35%, OR every non-fainted party member is >8 levels below the opponent.
If LOSE and the opponent is WILD: RUN branch. If LOSE and the opponent is a TRAINER or GYM LEADER: Gen 1 trainer battles CANNOT be fled. RUN will fail forever. Do not attempt it more than once. Go to ACCEPT_BLACKOUT.

PHASE 3 - EXECUTE THE COMMITTED BRANCH ONLY:
- ENGAGE: open FIGHT, pick the highest-power damaging move (never a stat-lowering/utility move like GROWL/LEER/SAND-ATTACK), repeat until win or until the fight flips to LOSE mid-battle, then re-triage ONCE.
- RUN: follow the verified recipe (read mem_0084 once if present): single presses DOWN, RIGHT, A, one press per get_game_state check. If RUN says 'can't escape', stop immediately and switch to ACCEPT_BLACKOUT.
- ACCEPT_BLACKOUT: you are trading a party wipe for a free heal at the last Pokemon Center. Be efficient about it - cap the whole branch at 15 presses. On the forced-switch screen, pick the LOWEST-level healthy mon, confirm, then each turn use the lowest-damage / non-damaging move (or just the default slot-1 move) and let the opponent finish you. Cycle the party until the blackout text appears and you wake in a Pokemon Center. Then complete.

ANTI-LOOP LAWS (hard, non-negotiable):
1. Before every press_buttons, and after every get_game_state, diff the new state against the previous one. If NOTHING changed (same context, same menu, same HP, same text frame), count it as a no-op.
2. Two no-ops in a row with the same input = change the input (press B to back out of the current menu, or use a direction key instead of A). Never press the identical button a third time.
3. Four consecutive no-ops = STOP. Call complete_direct_objective with a diagnostic describing the exact frame you are stuck on. Do not keep pressing.
4. The harness warning 'Movement attempted but coordinates unchanged (possibly blocked)' is EXPECTED and HARMLESS in battle context - the cursor does not move on the world grid. IGNORE it. Never let it make you re-plan navigation.
5. You may read process_memory at most ONCE per memory id, and call run_code at most TWICE total. Do not re-read a recipe you already have.
6. Do not change strategy after committing except for the single allowed ENGAGE->LOSE re-triage.
7. Do not use PKMN to voluntarily switch when you are winning; voluntary switches give the opponent a free hit.

Keep every step's reasoning to one short line: current frame, branch, next press. No type-matchup essays.
