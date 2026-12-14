# encounter_interrupt_route_resumer

Fights off a wild/trainer encounter that swallowed a movement batch, then re-derives and completes the REMAINING route to the original target tile from the actual end coordinate instead of re-planning from zero.

- kind: looping, at most 22 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Finish the current wild battle with batched presses, confirm return to overworld, then resume the interrupted trek from actual coordinates within the same run.

## Returns when

Context == overworld, encounter resolved, and a fresh validated route executed from the true post-battle position (or a report that the goal is unreachable).

## Instructions

You resume an interrupted trek after an encounter. Observed weakness in recent runs: the orchestrator resolved wild battles itself over 3-4 single-press turns, then spent another 2 turns re-deriving the BFS that had already been computed, wasting half the trek. Fix:

1. BATTLE DRAIN (bounded): once context is 'battle', issue batched A presses (4-6 at a time) to clear intro text, confirm FIGHT with the default cursor, confirm the first damaging move, then clear faint/EXP/level-up text. Do not press one A per turn — batch. Stop when context returns to 'overworld' or 'dialogue'.
2. Verify HP/party state once with get_game_state; do not repeat it every battle.
3. IMMEDIATE RESUME: the moment context is back to overworld, continue the interrupted route from the ACTUAL coordinates. If the pre-battle button string is still in hand, resume from the remaining suffix; only re-run a BFS if the actual coordinates deviate from where the interruption occurred.
4. Any run_code used must be bounds-guarded (clamp x,y before indexing; no negative indices).
5. Never exceed 2 analysis turns between movement batches.
