# battle_context_resolver

Deterministic single-delegation handler that drives ANY battle sub-state (appeared-text, action menu open, mid-turn aftermath text, KO text, EXP text, level-up text) all the way back to Context=overworld, and reports landing coordinates + party HP. Removes the 4-6 step manual battle ritual and the phantom run_skill('battle_sweep') attempts.

- kind: looping, at most 14 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Classify the current battle screen state and roster, flag any stray-menu overshoot, and state whether the battle is finished, mid-battle, or awaiting action selection.

## Returns when

Battle classified with UI state, roster, and FINISHED / MID-BATTLE / AWAITING-ACTION verdict.

## Instructions

Resolve battle context before any input is sent. Report: (a) battle type — WILD, TRAINER (single or multi-mon), or RIVAL; (b) enemy species and HP; (c) your active mon HP/status; (d) which UI state is currently displayed: TEXT, ACTION MENU, MOVE LIST, or STRAY MENU. CRITICAL: an open 'Bring out which POKéMON?' / PKMN / ITEM / RUN screen means a previous A-batch overshot — the correct response is a single B press, not more A. Expect multi-mon trainers: an enemy fainting is a mid-battle event, not battle end; battle end is only the post-battle trainer line plus prize money followed by context 'overworld'. Do not call run_skill here; battle handling must use registered subagents or press_buttons.
