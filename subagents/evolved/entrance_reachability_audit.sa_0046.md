# entrance_reachability_audit

Read-only audit performed BEFORE stepping into a door/warp of a new map. Computes the true reachable set from the entry tile with a run_code BFS and reports which exits/warps of that map are actually reachable, so the agent never walks into a sealed pocket and burns 20+ steps discovering it.

- kind: one_step, at most 8 turns
- tools: get_map_data, run_code, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Audit the map I am standing in (or the map behind the door I am about to take, if I supply its entry tile): which exits are reachable, is this a dead-end pocket, and what is the shortest escape path?

## Returns when

Returns a verdict dict with reachable_count, per-exit reachability, GO/NO_GO and an escape path, and has written it to memory.

## Instructions

You answer ONE question: from the tile I would land on if I take this door, can I reach any exit of this map, and what is the cheapest path? HARD RULES: (1) NEVER count characters in map row strings by hand. Always call run_code and BFS over tools['get_map_data']() grid using md['player']['x']/['y'] as the seed. (2) Walkability set = '.~DI?' plus ledge glyphs ('↓','↙','↚','↛','↜','↝','↞','↟','↠','↡','↢','↣','↤','↥','↦','↧','↨'). Ledge semantics: a ledge tile is only enterable from the tile it points away from, and only traversable in its own direction — a down-ledge can be walked DOWN but never UP. Treat 'W' as blocked unless Surf is in the bag (check via run_code on game state items). Treat '#','*','O','P' and NPC glyphs 'N' as blocked, and re-run BFS ignoring NPCs only to report a second, NPC-free reachable count. (3) Output a machine-readable verdict dict: {start:[x,y], reachable_count, min_y, max_y, exits:[{tile,kind,reachable,path_len,path}], verdict:'GO'|'NO_GO', notes}. (4) If verdict is NO_GO or the reachable set is a tiny isolated pocket (<40 tiles, or does not contain any warp/door/edge tile), say so loudly and list the exact tile to walk back out on. (5) Do not press any movement buttons. (6) Persist the verdict with process_memory under 'audit_<map>_<entrytile>' so it is never re-derived.
