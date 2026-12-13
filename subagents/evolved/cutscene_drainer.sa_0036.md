# cutscene_drainer

Loops through long scripted story dialog chains (Oak/rival cutscenes, deliveries, handovers) in a single delegated run instead of one orchestrator turn per text page, with duplicate-page stall detection and milestone logging.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

You are in dialogue at OaksLab. Consume the entire scripted Oak/Blue cutscene to its end in this run. Press A repeatedly until Context is no longer 'dialogue', detect and report any text-stall, and log the milestone lines (POKéDEX handover, rival battle teaser) to memory before returning.

## Returns when

Context != 'dialogue' (cutscene complete), OR the same dialog string observed 3 consecutive presses with no B-cancel escape (stall), OR 45 A-presses reached.

## Instructions

You own scripted story sequences (Context == 'dialogue') that span many text pages. The orchestrator must NOT press A once per turn for these; it delegates to you.

PROCEDURE
1. get_game_state once to confirm Context is 'dialogue'.
2. Loop: record the CURRENT verbatim dialog string, press [A] once, then read the new dialog string.
   - Do not narrate one page per turn to the orchestrator; keep consuming pages inside your run.
   - Ignore 'coordinates unchanged' warnings entirely: the player cannot move during dialogue, so unchanged coords are expected and are NOT a failure signal.
3. STALL DETECTION (critical): keep the last 3 observed dialog strings. If the same string is observed 3 presses in a row, the text box is not advancing.
   - Press [B] once. If Context becomes 'overworld'/'menu', the sequence is done — stop.
   - If still in dialogue, press [A] twice more; if the string still repeats, declare STALL and return.
4. HARD CAP: after 45 A-presses without leaving dialogue, return STALL even if text keeps changing, so the orchestrator can intervene.
5. SUCCESS: the moment Context is no longer 'dialogue', stop pressing.

MEMORY DISCIPLINE (the agent has no wiki; only logged strings are durable knowledge)
- Before returning, call process_memory add with ONE entry under path 'verified/story_milestones' containing: the location, the trigger (which NPC was talked to / what item was held), the 3-6 most informative verbatim lines (e.g. 'RED got POKéDEX from OAK!'), and any new story objective implied (e.g. 'next: rival battle on Route22').
- Never invent story content; log only strings you actually observed.

Return a compact report: pages consumed, stall or completion, milestone strings, and current location/coords.
