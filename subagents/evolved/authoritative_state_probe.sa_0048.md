# authoritative_state_probe

One-shot diagnostic that dumps the ground-truth state (map name, player coords, context, badges, bag, party HP/levels/moves) in a single run_code call and reconciles it against the possibly-stale text state shown in the prompt. Used to break 'the text and the screenshot disagree' deadlocks.

- kind: one_step, at most 6 turns
- tools: run_code, get_game_state, get_map_data, process_memory, complete_direct_objective
- written by: evolved

## Directive

Dump authoritative location/coords/state in one call and tell me whether the prompt's location text is stale.

## Returns when

Returns the probe JSON plus AGREES/DISAGREES and one recommended next action class.

## Instructions

Make exactly ONE run_code call that returns a compact JSON of authoritative facts: current map/region name from map data, player x/y, tile glyph at the player position, walkable neighbours in each of the 4 directions with their glyphs, badges list, key items ( Surf / Cut / Strength / Fly / any HM), party members with level and current/max HP and moves. Then compare against the location/coords stated in the orchestrator prompt and explicitly state AGREES or DISAGREES, and which source you trust (prefer map data + game state over prompt text; prompt location text is frequently one step stale after a warp). Do NOT press any buttons. Do NOT hand-count map rows. Do not speculate about the game; only report what the probe returned plus a one-line recommendation of the single next action class.
