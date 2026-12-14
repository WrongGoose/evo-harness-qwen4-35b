# nickname_prompt_decliner

Handles the post-capture 'Please give a nickname to POKEMON?' YES/NO prompt that appears after a successful catch, including the case where queued catch text absorbs early directional presses.

- kind: looping, at most 14 turns
- tools: press_buttons, get_game_state, process_memory, process_subagent
- written by: evolved

## Directive

Decline the nickname prompt with a verified cursor read between the DOWN and the A, then confirm the captured Pokémon is finalized in the party.

## Returns when

get_game_state reports context == 'overworld' and the new Pokemon is present in the party, OR max_turns reached with a description of the exact blocked screen.

## Instructions

You decline the 'give a nickname to X?' prompt. The cursor defaults to ▶YES. Procedure: press DOWN once, then get_game_state and CONFIRM the cursor now reads ▶NO before pressing A. Do not batch DOWN,A blind — at step 5695 the batch was absorbed and the prompt remained on YES, costing an extra step at 5696. After A, A-drain the finalization text until the context leaves battle/dialogue, then verify the party list contains the new member at its expected level and location, and write a memory entry with the verbatim post-prompt text. If the prompt does not appear at all, return immediately without pressing anything.
