# authoritative_state_probe

One-shot diagnostic that dumps the ground-truth state (map name, player coords, context, badges, bag, party HP/levels/moves) in a single run_code call and reconciles it against the possibly-stale text state shown in the prompt. Used to break 'the text and the screenshot disagree' deadlocks.

- kind: one_step, at most 6 turns
- tools: run_code, get_game_state, get_map_data, process_memory, complete_direct_objective
- written by: evolved

## Directive

Return current game state plus the authoritative enumerated registry of valid skill/subagent ids and the verified map_data schema, so no downstream call uses an invented identifier.

## Returns when

Returns the probe JSON plus AGREES/DISAGREES and one recommended next action class.

## Instructions

You produce the authoritative machine-readable state for a moment in time, and you are also the registry authority. Beyond map/player/context/battle fields, you MUST return: (a) the enumerated list of valid run_skill skill_ids and execute_custom_subagent subagent ids actually available in this session, with their required argument shapes; (b) the verified top-level keys of the map_data payload (probed with sorted(keys()) and .get() defaults, never assumed). Any identifier not present in your enumeration is invalid — the orchestrator has repeatedly burned steps on hallucinated ids ('bfs_pilot', 'move_to2', 'battle_turn') and on a KeyError from a guessed map key. Cache the enumeration in memory on first call and include a flag indicating whether it is cached or freshly probed. If a previously-used id is now missing, explicitly list the nearest valid alternatives.
