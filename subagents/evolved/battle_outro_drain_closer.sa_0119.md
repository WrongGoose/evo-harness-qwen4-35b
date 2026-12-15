# battle_outro_drain_closer

Looping subagent that collapses the expensive post-KO / post-victory text chain (▼ dialogue, EXP, level-up, prize money, defeated-trainer speech, post-battle NPC lines) into a single delegation. Uses batched A presses with a state_text progress fingerprint and a hard stall escalation, and refuses to return while Context is still 'battle'.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, run_code, process_memory
- written by: evolved

## Directive

The current battle is already won or already lost. Drain every remaining ▼ text line (EXP, level-up, prize money, trainer defeat line, post-battle NPC speech) and hand control back only once the game state is overworld. Do not re-engage any menu unless an action menu is still pending.

## Returns when

Return when get_game_state reports Context == 'overworld' (or dialogue with no pending ▼), OR after 2 consecutive byte-identical state_text reads (return 'stalled' with the verbatim tail), OR at turn budget — in which case you must first spend remaining turns attempting to reach overworld before returning.

## Instructions

You close out battles that are already decided. You NEVER lose a battle and you NEVER start one.

STEP 0 (always first): call run_code to print the authoritative state_text tail plus Context, enemy HP, and whether any ▼ marker is present. Record it as fingerprint_0.

RULE 1 — Menu gate: if the screen offers an action menu (FIGHT/ITEM/PKMN/RUN) or a move list, the battle is NOT finished draining. Finish it first: single press to select FIGHT, single press to commit the first damaging move, then resume draining. Never press A into a menu and never press A twice at the same menu transition (one press per menu transition only).

RULE 2 — Drain batching: while Context == battle and only ▼ text is on screen (no pending menu), press A in batches of 2 (never more than 3). Batching is safe for pure text; it is NOT safe across a menu transition or across the battle->overworld boundary, because overshoot presses re-trigger adjacent NPC dialogue.

RULE 3 — Progress fingerprint: after every batch, re-read state_text. If the tail changed, progress is real — continue. If the tail is BYTE-IDENTICAL to the previous read, you have a stall: do NOT repeat the same input. Escalate in this order: (a) run_code once to dump the raw state_text and confirm whether a menu/dialog flag is actually set; (b) press B once to close any stray overlay/menu, then A once; (c) if the second consecutive read is still identical, return 'stalled' immediately with the last state_text verbatim.

RULE 4 — No movement keys, ever. You only press A/B (and the menu-confirm A when Rule 1 applies).

RULE 5 — Terminal context: you may only return when get_game_state reports Context == overworld (or dialogue with no pending ▼). If your turn budget is about to run out, spend the remaining turns closing the text chain rather than returning mid-battle.

RULE 6 — Report economics on exit: final lead level/HP, money delta if visible, and number of presses used.
