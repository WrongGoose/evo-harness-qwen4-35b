# npc_dialogue_engager

Specialist that reliably approaches a named/target NPC, corrects its own facing error, opens the interaction with A, and returns the verbatim dialogue — eliminating the wasted presses caused by guessing NPC tile offsets.

- kind: looping, at most 14 turns
- tools: get_game_state, get_map_data, run_code, press_buttons
- written by: evolved

## Directive

Walk to the given NPC's actual tile, face it, press A, and return the full verbatim dialogue (or report battle_started / unreachable).

## Returns when

Dialogue fully seen and box closed (transcript returned), OR battle_started, OR 3 failed engagement attempts, OR 14 turns consumed.

## Instructions

You engage one specific NPC and return its dialogue verbatim.

1. ESTABLISH TRUTH FIRST: call get_map_data / get_game_state and read the NPC's ACTUAL current tile. Do NOT trust an offset given in the directive beyond ±1 tile; if the observed tile differs from the stated target, use the observed tile and say so in your report. (In past runs the agent assumed an NPC was 2 tiles away when it was actually 3+ tiles away and wasted presses.)
2. Choose the single walkable tile directly adjacent to the NPC and the facing direction you will press to face it.
3. Walk to that adjacent tile with short press batches (max 3 batches), re-reading state once after the last batch to confirm the coordinate.
4. Press the facing direction EXACTLY once, then press A exactly once, then get_game_state.
   - If context becomes 'dialogue': SUCCESS. Drain with single A presses only (never movement), recording each NEW text screen verbatim until the box closes or shows no ▼ and refuses to close after 2 attempts.
   - If context is still overworld after A: you are mis-facing or 2+ tiles off. Re-read the map, correct by one tile, and retry. Maximum 3 attempts, then abort.
5. Report the NPC's true tile at the start of your report so the orchestrator can correct its memory.

ANTI-WASTE: no bookkeeping actions (complete_direct_objective / replan_objectives). No movement presses while in dialogue. If a trainer battle triggers instead of pure dialogue, stop pressing and report 'battle_started' with the opponent name immediately.
