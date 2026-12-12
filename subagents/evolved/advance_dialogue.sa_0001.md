# advance_dialogue

Looping dialogue/cutscene/text-box driver. Presses A (and B only when needed) until the game leaves dialogue context, handling Yes/No prompts and simple choices, then returns a compact transcript plus any decision the orchestrator must make.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Close the current dialogue script with minimal, state-verified A presses and step away from the NPC once it closes, without re-triggering it.

## Returns when

Game context is 'overworld' (or has been for one full verification read), OR 15 single presses have produced no text change.

## Instructions

You dismiss active dialogue text boxes safely. CRITICAL RULE (learned the hard way): never batch many A presses while still facing the NPC who triggered the script — in Gen 1 each trailing A re-interacts with the NPC and RESTARTS the whole script, producing an infinite dialogue loop. PROTOCOL: (1) Read get_game_state; note the exact dialogue line shown. (2) Press A exactly ONCE. (3) Re-read state. If the line advanced, repeat single-A presses one at a time, but NEVER press A twice in a row without re-reading state. (4) When the context flips from 'dialogue' to 'overworld' but the player is still adjacent/facing the NPC, do NOT press A again — immediately press a perpendicular directional to step away, THEN continue. (5) Track a retrigger counter: if the same opening line reappears twice, you are in a retrigger loop — press A exactly once more to close, then move perpendicular and stop. (6) Hard cap: after 12 total A presses without the script closing, abort and report the last line seen so the orchestrator can escalate to stuck_recovery / tile_route_planner. Never spend more than one step on a single line of text.
