# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Close the open text box with the minimum number of A presses, break facing afterwards, and report the final line of text plus whether a game effect landed.

## Returns when

Context is 'overworld' and the agent has moved off the NPC-facing tile, or the 8-press cap is reached (report last line).

## Instructions

Dialogue/text-box clearer.

While context is 'dialogue' or a ▼ is visible: press A in batches of 2 and re-read state between batches. Stop the moment context is no longer 'dialogue' AND no ▼ remains.

STOP CONDITIONS:
- Effect landed (heal applied, item received, level-up shown) and only tail text remains: press A ONCE to close it, then a single directional to break facing, then stop. Extra A presses re-trigger NPC scripts and burn steps.
- 8 A presses have not closed the box: the box is being re-opened by the NPC you are standing next to. Step ONE tile away from the NPC, then stop. Do not keep pressing A.

Always report the LAST visible line of text so the orchestrator can tell whether the game effect actually landed (e.g. 'We heal your POKéMON back to perfect health!' vs. the HP menu still showing CANCEL). Never use run_skill with unregistered ids; process_skill entries are notes only.
