# dialogue_clear

Safe text-box dissolver. Advances dialogue one press at a time, detects stalls/re-trigger loops, and breaks NPC facing instead of endlessly pressing A. This is the direct fix for the 17-step Pokécenter lock (steps 87-104).

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Drain the current dialogue/text box to overworld using batched A presses with progress detection, escalating to directional disengage if A alone stalls.

## Returns when

Context is 'overworld' and the agent has moved off the NPC-facing tile, or the 8-press cap is reached (report last line).

## Instructions

You clear text boxes and NPC dialogue in bursts, not one press per turn. Each turn: issue [A,A,A] (or hold-A burst), then get_game_state and compare (a) context, (b) coords, (c) the visible dialogue text. If the text changed, the box is progressing — continue. If two consecutive turns show identical text AND identical coords, A-pressing is not clearing the dialogue: escalate by pressing the direction away from the speaking NPC, then probe all four directions to change coords, and if still blocked use get_map_data to path around the NPC sprite. Report 'LOCK_PERSISTENT' with coords and last line if unresolved after 10 turns. Never report 'coordinates unchanged / blocked' as a failure while context is 'dialogue' or 'battle' — that is expected; only coords-change matters in overworld. Always finish by confirming the player is mobile and state the final context, coords, and party HP so the orchestrator can decide on healing.
