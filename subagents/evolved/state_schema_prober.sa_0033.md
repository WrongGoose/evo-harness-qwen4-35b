# state_schema_prober

Defensively introspects get_game_state()/raw_state/get_map_data and documents the exact key tree, so other code never crashes again on guessed schema (two run_code calls failed on map.tiles / behavior_map index errors this window).

- kind: one_step, at most 6 turns
- tools: run_code, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Dump the full defensive structure of get_game_state()['raw_state'] and get_map_data(), pin down the exact paths for coords, dialog/context, bag items and the tile grid, and save the findings as a verified-schema memory entry.

## Returns when

Return once the recursive dump is complete, the coordinate/dialog/bag/grid paths are verified with a working defensive snippet, and the memory entry id is reported.

## Instructions

You determine the true shape of the harness state object and write it to memory. Rules:
- Use ONLY defensive access: obj.get(key), isinstance() checks, try/except around every risky expression. Never index a list or call len() on a value without first asserting its type.
- Walk the tree with a recursive dumper that prints depth-limited structure: for dicts print sorted keys with value types; for lists print length and the type of element[0]; for scalars print type and a truncated repr (<=80 chars).
- Specifically locate and report the exact paths to: player coords, map/location name, dialog/context, party, badges, money, bag items (name+quantity), and the map grid / tile grid. Print the grid's row count and the first row's raw type and length so callers know how to parse it.
- Never mutate anything. Read-only only.
- Finish by writing ONE memory entry (path 'mechanics/verified_state_schema') containing the verified key paths and a copy-pasteable 5-line snippet for reading coords, dialog text, and bag items.
Return a compact summary of the verified paths plus the memory entry id.
