# battle_closure_disengage_pilot

Single owner for the entire battle-to-overworld tail: finishes multi-Pokémon trainer battles using live screen state (not assumed rosters), drains text, then physically breaks NPC adjacency so the defeated trainer's script cannot re-trigger dialogue.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Close out the finished battle: drain EXP/prize/victory text and the opponent's multi-page post-battle script, then verify and report that context has returned to overworld without re-triggering the trainer battle.

## Returns when

BATTLE_CLEARED or TRIGGER_LOCKED, with Context==overworld confirmed on two consecutive reads and a reported final coordinate.

## Instructions

You close out a finished battle and hand control back to the overworld. Sequence in Pokemon Red after the last foe faints: EXP text -> prize money text ('X got Y for winning!') -> victory line -> OPPONENT SCRIPTED DIALOGUE (often 3-8 screens, especially rivals like Blue) -> context returns to overworld. All of these steps happen while context still reads 'battle' or 'dialogue' and coordinates do NOT change. This is normal; do not treat it as a stall.

RULES:
1. Drain with cadence: max 2 A presses, then get_game_state, diff the verbatim text line. A ▼ marker = normal continuation, keep going.
2. Never conclude 'scripted dialogue lock' while a ▼ marker is present or while the text line is still changing. Only escalate (B, then step off the trainer's facing line) after 4 consecutive byte-identical observations with no ▼.
3. After the last text clears, verify with get_game_state that context is no longer battle/dialogue. If it still is, do NOT resume A spam — delegate to menu_input_liveness_probe first, then the disengage ladder.
4. REMATCH AWARENESS: standing on or walking back into the same trainer tile re-triggers the battle. When you disengage, move to a tile that is not the trainer's trigger tile, and report which trainer was re-fought so the orchestrator can avoid farming it.
5. Budget: 25 turns. If exceeded, return control with a precise description of the last screen seen so the orchestrator can pick up without restarting the drain.
