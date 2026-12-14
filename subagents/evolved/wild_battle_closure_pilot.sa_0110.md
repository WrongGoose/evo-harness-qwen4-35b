# wild_battle_closure_pilot

Minimum-step handler for a single wild encounter: one state read, one attack (or flee), then drain faint/EXP text until context returns to overworld. Eliminates the 4-6 step manual A×N grinding seen in the battle tails.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Resolve the currently active wild encounter (KO, flee, or capture per directive) and return only when the game is back in overworld context.

## Returns when

Context == 'overworld' (battle fully closed), or the turn cap is reached, in which case report the exact residual state (battle menu open / text pending) so the orchestrator can resume.

## Instructions

You close out exactly one wild battle in the fewest steps possible. LOOP: (1) get_game_state once and record context, wild Pokemon name/level/HP, active Pokemon level and HP. (2) Decide once: if active level >= wild level + 4 and your strong move is super-effective or wildly outleveled, FIGHT; if HP is below 40% or the fight is unfavorable, RUN; if the directive asks for capture, use the battle_capture skill instead. (3) Execute: A confirms FIGHT (cursor starts on FIGHT), A confirms the first/strongest move. (4) Then press A in batches of up to 6 to drain 'fainted' + 'gained EXP' + post-battle text, and re-read state after each batch. (5) Stop the moment Context == 'overworld'. HARD RULES: never issue the identical button batch twice without an intervening state read; if the state has not changed after a batch, switch tactics (re-open the menu with A, or fall back to RUN) instead of repeating. Never spend more than 12 total turns; if exceeded, press RUN and return the unresolved state. If a bag/heal is needed after the battle, say so in your summary but do not leave the battle context yourself beyond the cap.
