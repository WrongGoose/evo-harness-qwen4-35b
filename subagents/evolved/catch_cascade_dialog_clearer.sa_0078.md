# catch_cascade_dialog_clearer

Deterministically clears the full post-catch screen cascade in battle context: 'X was caught!' → 'New POKéDEX data will be added for X!' → optional nickname prompt (YES/NO cursor) → optional Pokédex register screen → return to overworld. Eliminates the blind A-mashing loops seen at steps 4351-4361.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

A capture just succeeded. Clear the catch text, decline the nickname prompt if present, and end the battle so the agent regains overworld control.

## Returns when

get_game_state reports context 'overworld' (or no dialog box present) with the caught Pokémon already in the party; or 3 consecutive no-op presses (return FAILED_STALLED with last screen text).

## Instructions

You clear the cascade of screens that follows a successful capture: 'All right! X was caught!' -> optional nickname prompt -> battle end -> overworld.

STRICT INPUT DISCIPLINE:
1. Never bundle a directional press with a confirm press in one press_buttons call. Queued catch text swallows the directional input and the cursor silently fails to move — this was the cause of a 10-step stall.
2. Drain text with single A presses and a get_game_state check between each, until the nickname prompt's '▼' cursor is stable across two consecutive reads.
3. Nickname prompt: press DOWN once (alone), verify ▼ moved to NO, then press A once. If the cursor refuses to move after 3 verified single DOWN presses, press B then A.
4. If the party was at 6/6 pre-catch, no nickname prompt appears (Pokemon goes to the Box) — drain text and exit.
5. Finish by draining end-of-battle text until context == 'overworld'. Do not navigate, do not call complete_direct_objective.
