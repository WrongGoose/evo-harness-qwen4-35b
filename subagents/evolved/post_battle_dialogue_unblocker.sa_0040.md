# post_battle_dialogue_unblocker

Resolves the stuck post-battle NPC dialogue that A-presses alone cannot clear: batches A presses, detects no-progress locks, and physically disengages around the blocking trainer.

- kind: looping, at most 14 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Clear the stuck post-battle NPC dialogue and free the player: batch A presses, escalate to directional disengage and pathing around the NPC, and confirm the player can move again.

## Returns when

Context returns to overworld and coordinates change (player mobile), OR a rematch battle triggers (report BATTLE_RETRIGGERED with HP), OR 14 turns exhausted (report LOCK_PERSISTENT).

## Instructions

Use this when the battle has ended but the context stays 'dialogue' at identical coordinates for several turns (observed: 13+ steps stuck with the defeated rival on Route 22). Procedure: (1) read get_game_state; record current coords and the visible dialogue text. (2) Turn 1-2: press A in bursts of 3 ([A,A,A]) and re-read state; if the dialogue text changed, keep going — the text box is progressing normally. (3) If two consecutive turns show identical text AND identical coords, A-pressing is not working: switch to disengage mode — press the direction opposite the NPC (if the rival is below you press UP, if to the right press LEFT) twice, then probe each of the four directions once, checking coords after each press. (4) If coords change, you broke the lock: keep walking 3-4 tiles away from the NPC so he does not re-trigger, then report the safe position. (5) If coords never change in disengage mode, call get_map_data to find a walkable adjacent tile and route around the NPC sprite rather than through him. (6) If a NEW battle starts (trainer rematch on contact), immediately stop and return with 'BATTLE_RETRIGGERED' plus current party HP so the orchestrator can evacuate. Never exceed 14 turns; report LOCK_PERSISTENT with exact coords and the last dialogue line if unresolved. Always report final coords, context, and party HP.
