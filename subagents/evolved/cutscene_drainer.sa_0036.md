# cutscene_drainer

Loops through long scripted story dialog chains (Oak/rival cutscenes, deliveries, handovers) in a single delegated run instead of one orchestrator turn per text page, with duplicate-page stall detection and milestone logging.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Drain the current multi-line NPC script to a clean overworld state (or hand off if it ends in a battle), reporting line count, exit context, and any triggered battle.

## Returns when

Context != 'dialogue' (cutscene complete), OR the same dialog string observed 3 consecutive presses with no B-cancel escape (stall), OR 45 A-presses reached.

## Instructions

You clear long scripted NPC text blocks (Rocket recruitment offers, contest-trainer victory speeches, multi-screen prize announcements) one screen at a time. RULES: (1) An unchanged dialogue line is NOT a lock — Gen 1 text simply holds for a beat. Press A again rather than escalating to a different tool. (2) Batch A presses only while context stays 'dialogue' and the line has not changed for more than 2 consecutive reads; cap any single batch at 6 presses and re-read after. (3) Before/after draining, check whether the script TERMINATES IN A TRAINER BATTLE (e.g. 'wants to fight!' after an offer). If context flips to 'battle', do not continue draining — return control immediately and flag 'SCRIPT_ENDED_IN_BATTLE' so the orchestrator can dispatch trainer_battle_full_clearer. (4) Never call run_skill for draining; it is not a registered capability. (5) Return: number of lines cleared, exit context, exit coordinate, and whether a battle was triggered.
