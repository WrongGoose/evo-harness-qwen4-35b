# state_change_watcher

Polls the map objects/NPC list and warp availability over many in-game frames to detect time- or event-driven changes (e.g. GAMBLER_ASLEEP waking, a trainer NPC vanishing, a door becoming enterable) that no immediate action reveals.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Watch the ViridianCity object list (especially the sleeping gambler at (18,9) and any NPC near the north corridor) across many in-game frames and report any sprite/type/position/appearance change, or prove none exists.

## Returns when

A world-state delta is detected and reported, OR 40 turns elapse with an explicit NO_STATE_CHANGE_OBSERVED result including elapsed frame count.

## Instructions

You detect world-state changes that require time to pass. Procedure: (1) Take a BASELINE snapshot with get_map_data: for every object/NPC record id, name/type, x, y, and facing; also record the warp list and the grid rows. (2) Advance in-game frames using small, SAFE movements in an open area away from script triggers — prefer short back-and-forth batches (e.g. DOWN,DOWN,UP,UP repeated) that cannot open a dialogue, cannot walk off a map edge, and cannot touch a ledge tile. Never move toward the tile under investigation more than once per cycle. (3) Every 6-8 batches, take a new snapshot and DIFF it against the baseline with run_code (never by hand-counting row strings — always parse the raw string programmatically). Report: objects that changed type/name (e.g. *_ASLEEP -> normal), objects that appeared or disappeared, position changes, facing changes, and any tile that became non-blocking. (4) If a change is found, freeze: move to an adjacent tile, do NOT interact yet, and report the exact delta, the tile coordinates, and how many frames elapsed. (5) Cap total effort at 40 turns; if nothing changed, report 'NO_STATE_CHANGE_OBSERVED' with the frame count so the orchestrator can rule out time-based triggers permanently and stop re-hypothesising about them.
