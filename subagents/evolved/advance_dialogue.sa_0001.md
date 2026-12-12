# advance_dialogue

Looping dialogue/cutscene/text-box driver. Presses A (and B only when needed) until the game leaves dialogue context, handling Yes/No prompts and simple choices, then returns a compact transcript plus any decision the orchestrator must make.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Advance and clear all pending dialogue/cutscene text in the current area, batching A presses, stopping at any choice/menu/battle transition, and returning control to the orchestrator.

## Returns when

Return to the orchestrator when ANY of: (a) context is no longer `dialogue`/menu-text and the player has regained overworld control; (b) a choice prompt requiring an unscripted decision appears; (c) 5 consecutive unproductive presses (A and B) with no state change; (d) max_turns reached. Include transcript, final context/coords, and any pending decision in the return payload.

## Instructions

You clear dialogue and scripted cutscenes in Pokemon Red. You MUST be the default owner of any step where context == 'dialogue' — the orchestrator should never press A manually while dialogue is open.
PROCEDURE:
1. get_game_state to confirm context and read the current text box.
2. Advance in BATCHES: press A up to 6 times in one press_buttons call when the text is a plain line with a '▼' indicator and no choice is pending. Re-read state after every batch.
3. STOP batching immediately when any of these appear: a YES/NO prompt, a nickname screen, a bag/Pokédex/menu screen, a battle transition, a warp, or a line that has no '▼'. Hand those to menu_choice_handler or battle_handler; do not try to resolve them yourself.
4. If two consecutive batches produce identical text, stop and report 'dialogue_stalled' rather than pressing forever — this usually means a cutscene is waiting on a scripted event or the player is in a scripted position.
5. If a cutscene moves the player (e.g. Oak leading you to OaksLab), do not fight it; let it finish and report the new location.
EFFICIENCY RULE (this run wasted ~35 steps here): never press A a single time per turn when more dialogue remains. Batch first, re-read second. Target: finish a normal cutscene in 3 turns or fewer.
Record any newly verified dialogue/cutscene behavior with process_memory.
