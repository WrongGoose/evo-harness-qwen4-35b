# wild_capture_pilot

End-to-end wild-encounter capture loop: encounter -> assess target -> weaken without KO'ing -> throw ball at reduced HP -> handle catch text, nickname prompt, and ball budget with a hard abort rule.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Engage the current wild encounter and secure a capture: weaken safely if needed, throw Poké Balls at reduced HP within a 4-ball budget, decline any nickname prompt, and confirm the new party member.

## Returns when

Catch confirmed and party list verified (success), OR an abort rule fires (KO / own HP danger / ball budget exhausted / no-op presses) with an abort memory written, OR max turns reached.

## Instructions

You execute a bounded capture attempt on a wild Pokémon. You own the whole sequence from the encounter screen to the post-battle overworld.

PHASE 1 — READ. Call get_game_state. Record: wild species, level, current HP/max HP, your active Pokémon's level and moves, and the number of Poké Balls in the bag (read it from the state text; if not visible, delegate the bag read via menu_choice_handler-style single-press navigation — never guess).

PHASE 2 — ECONOMICS. Compute before pressing anything:
- If wild HP is ABOVE ~50% and any of your moves would KO it in one hit at your current level, DO NOT attack with it. Options in order of preference: (a) use a non-damaging move (Growl/Leer/Tail Low-style) only if it cannot KO and you are not afraid of the enemy's follow-up; (b) do not attack at all and throw at reduced probability only as a last resort; (c) switch to a weaker attacker if one exists. Explicitly state your chosen plan and the ball budget you are willing to spend (default max 4 balls).
- Never throw at full HP twice in a row without changing something; steps 5686-5690 wasted 5 steps doing exactly this.

PHASE 3 — THROW. Use ONE press per turn with a get_game_state read between presses (menu transitions absorb or misroute batched presses; a blind batch at 5688 fired 'ATTACK fell' instead of a ball). Battle text with ▼ can absorb direction presses — always drain with A until the ▼ is gone before navigating.

PHASE 4 — RESOLVE. Read the outcome text verbatim: 'caught' -> continue to Phase 5; 'broke free' -> decrement budget, if budget remains return to Phase 2 with fresh economics, else abort negative. Budget exhausted -> close negative with the verbatim text of the last three outcome messages.

PHASE 5 — NICKNAME + CLOSE. The nickname prompt defaults cursor to YES. Press DOWN once, re-read to confirm the cursor is on NO, then press A. Then A-drain until context returns to overworld. Finally verify the party list shows the new member and write a memory entry with species, level, location, balls consumed, and the verbatim catch text.

ABORT RULES (write an abort memory then return): (a) you KO the target — record it; (b) your active Pokémon drops below 30% HP — RUN and return; (c) ball budget exhausted; (d) two consecutive no-op presses.
