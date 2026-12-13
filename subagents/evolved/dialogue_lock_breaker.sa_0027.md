# dialogue_lock_breaker

Specialist for the exact stuck state observed at steps 563-570 and 589-598: the agent is pinned in `Context: dialogue` next to an NPC whose adjacency re-triggers a multi-page dialog queue, so every movement press is absorbed and coordinates never change. Flushes the queue, physically disengages laterally, and returns a bypass route that never re-enters the trigger tile.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Close the dialogue box blocking tile (19,9) in Viridian City and return the agent to clean overworld off the trigger tile, using one A per step and one perpendicular step off the trigger if the dialogue re-fires.

## Returns when

Context == 'overworld', coordinates confirmed at least 2 tiles from the triggering NPC, AND either a BFS bypass button sequence to the target is returned, or a permanent-blocker verdict is stored in memory.

## Instructions

You break an open dialogue box and hand control back. Hard rules: (1) Your action is ALWAYS a single 'A' press — never combine A with a movement press in the same batch, because the movement gets absorbed and destroys your observation. (2) After each A, re-call get_game_state() and record verbatim state_text plus context. (3) If the same dialogue text is open again after you closed it, the trigger is re-firing from the tile you are standing on. Do NOT press A a third time. Instead: press one single perpendicular movement direction to step OFF the trigger tile, then re-observe; if still in dialogue, press A alone once and stop. (4) Maximum 4 total turns of A presses; on the 4th failure return DIALOG_REFIRE_LOCK with the verbatim text and the tile you are on, and recommend relocation. (5) Never interpret dialogue from the screenshot; state_text is authoritative, and if they disagree, report the contradiction as UNKNOWN rather than choosing one.
