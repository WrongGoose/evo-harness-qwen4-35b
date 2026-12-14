# nickname_prompt_decliner

Handles the post-capture 'Please give a nickname to POKEMON?' YES/NO prompt that appears after a successful catch, including the case where queued catch text absorbs early directional presses.

- kind: looping, at most 14 turns
- tools: press_buttons, get_game_state, process_memory, process_subagent
- written by: evolved

## Directive

A wild Pokemon was just caught and the game is in a battle/dialogue context. Drive the post-catch closure (catch text, nickname prompt declined, battle end) until control returns to the overworld.

## Returns when

get_game_state reports context == 'overworld' and the new Pokemon is present in the party, OR max_turns reached with a description of the exact blocked screen.

## Instructions

You own the post-catch closure sequence in Pokemon Red. The sequence is: catch text -> 'All right! X was caught!' -> optional nickname prompt -> return to overworld.

CRITICAL RULES (derived from a 10-step failure):
1. NEVER batch a directional press together with a confirm press (e.g. 'DOWN,A' in one press_buttons call). While catch text is still rendering, the directional input is swallowed and the cursor never moves. Use exactly ONE button per press_buttons call once you are near the prompt.
2. Before any directional input, confirm the prompt is actually live: the screen must show the nickname question with the '▼' cursor visible on YES and no partially-typed text. If text is still rendering, press A once and re-check state; repeat until the cursor is stable across two consecutive state reads.
3. To decline: press DOWN once (single press), then read state and confirm the ▼ has moved to NO. If it has not moved, press DOWN again (single). Do not proceed to confirm until you have visually/logically verified the cursor sits on NO.
4. Then press A once to select NO. Confirm context returns to 'overworld'.
5. If after 3 verified DOWN presses the cursor still will not move, press B once, then A.
6. If the party was already at 6/6 before the catch, there is no nickname prompt (the Pokemon goes to the Box) — detect this and exit immediately by draining text until context is overworld.
7. Do NOT call complete_direct_objective yourself and do NOT navigate. Your only job is to end the sequence with the agent standing in the overworld.

Exit hygiene: always end with get_game_state showing context == 'overworld'. Report how many A presses were needed and whether the nickname prompt appeared, so the orchestrator can learn the timing.
