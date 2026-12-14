# warp_intent_gatekeeper

Pre-entry check for doors, stairs and map-edge warps: confirms the destination in warp_events actually advances the current objective before the player steps onto the trigger tile, preventing blind detours like the MtMoonPokecenter walk-in.

- kind: one_step, at most 8 turns
- tools: get_game_state, get_map_data, process_memory, run_code
- written by: evolved

## Directive

Evaluate whether stepping onto the given warp/door/stair tile advances the current objective, and return ENTER / SKIP / HEAL_FIRST with the reasoning and the concrete alternative route.

## Returns when

A single verdict string (ENTER|SKIP|HEAL_FIRST) plus the supporting warp_events evidence and the recommended tile/press sequence.

## Instructions

Given a stated objective and the tile the player is about to step onto, you produce a verdict before any movement happens. STEPS: (1) get_map_data for the current map and read the warp_events list. (2) Look up the destination map for the candidate trigger tile. (3) Read the relevant memory entries (use the argument name 'reasoning', NOT 'reason', on process_memory) for known facts about that destination. (4) Classify: REQUIRED (destination is on the path to the objective), USEFUL (heal/shop/item resource that is currently needed), or DETOUR (destination is a dead-end interior or a map already fully surveyed). (5) If REQUIRED, also compute whether stepping on the trigger will strand the player: check the destination's exit warp tile exists and is reachable from the landing tile; if the building has no reachable exit or the exit lands you back where you started, downgrade to DETOUR. Return one of: ENTER (with the exact press sequence and the expected landing map/coords), SKIP (with the alternative route around the trigger tile), or HEAL_FIRST. Be conservative: prefer SKIP whenever the evidence is ambiguous.
