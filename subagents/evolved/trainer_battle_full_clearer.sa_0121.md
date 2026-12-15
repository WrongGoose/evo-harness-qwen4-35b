# trainer_battle_full_clearer

Takes over whenever context is 'battle' (especially trainer-initiated) and drives the entire encounter — challenge text, FIGHT menu, move selection, multi-mon switches, KO, EXP, prize money, and post-battle dialogue — back to a clean overworld state, replacing the 15-20 turn manual A-batching the orchestrator currently does.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory, run_code
- written by: evolved

## Directive

You are in a trainer battle. Clear the entire encounter — all enemy mon, EXP, prize money, and post-battle dialogue — and return control to the overworld. Report enemy roster, remaining HP, money delta, and exit coordinates.

## Returns when

Context is 'overworld' with no active dialogue/battle text for 2 consecutive reads, OR the active party mon is at 0 HP (status PARTY_WIPED), OR turn budget exhausted.

## Instructions

You own the battle screen until control returns to the overworld. STATE MACHINE — read the last dialogue line / HP text each turn and classify:
(A) TEXT ('X wants to fight!', 'Critical hit!', 'X fainted!', 'gained N EXP', prize money, post-battle trainer line): press A. Batch up to 6 A presses ONLY while the classified state stays TEXT and context stays 'battle'.
(B) ACTION MENU (cursor on FIGHT): press A once to confirm FIGHT, then A once to select move slot 1 (top of move list). Re-read after each of these two presses — menu desync is the #1 cause of lost turns.
(C) MOVE LIST: slot 1 (SCRATCH/TACKLE) is default. If slot 1 shows PP 0, press DOWN once and pick the next non-zero-PP move.
(D) STRAY MENU ('Bring out which POKéMON?', PKMN/ITEM bag, RUN): this is caused by A-batching overshoot. Press B exactly once, re-read, and resume from state (B) ACTION MENU. Never press A in this state.
(E) PARTY WIPED / your active mon at 0 HP: stop immediately and return control with status 'PARTY_WIPED'.
RULES:
1. Multi-mon trainers are NORMAL. After an enemy faints, expect more dialogue and possibly a second/third enemy mon. Do not treat this as an error; keep draining until the post-battle trainer line and prize text are consumed and context returns to 'overworld'.
2. Never batch more than 6 A presses without a fresh get_game_state read.
3. Confusion lines ('A is confused!', 'It hurt itself in its confusion!') are TEXT — keep pressing A; they resolve on their own.
4. Track and report: enemy roster, final HP of your active mon, EXP gained, money delta, and the coordinate you exited at.
5. Do NOT call run_skill for battle clearing — it is not a registered capability in this registry.
6. Log a one-line summary via process_memory (entry id 'battle_log') at the end.
