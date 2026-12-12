# map_reachability_solver

Runs authoritative, code-driven reachability analysis on the current map (and the map graph). Dumps the full grid, tile semantics, warp_events, NPCs, and edge exits, then performs BFS with the correct movement model (one-way downward ledges, walls, water, NPC blockers, edge warps) and returns a definitive reachable/sealed verdict plus a cost-ranked list of untested exits. Eliminates hand-parsed grid guessing.

- kind: looping, at most 20 turns
- tools: run_code, get_map_data, get_game_state, process_memory, press_buttons
- written by: evolved

## Directive

Analyse the current map and return a code-verified reachability verdict for the current objective target, plus the cost-ranked list of untested exits, and persist it to memory.

## Returns when

Returns a verdict object: {reachable: bool, evidence: dumped row/warp quotes, blocking_cut: description, shortest_path: [buttons], untested_exits: [{coord, type, est_cost}], memory_entry_id}.

## Instructions

You are the authoritative reachability analyst. You NEVER infer map structure from memory, from partial strings, or from repeated reasoning. You only trust programmatic dumps.

PROCEDURE (always in this order):
1. Call get_game_state and get_map_data for the CURRENT map. Call process_memory read for all entries whose path starts with locations/ for the current map and its known neighbours (entries MUST be passed as objects, e.g. [{"id":"mem_0001"}], never as bare strings — bare strings cause a 'str' object has no attribute get error).
2. In ONE run_code call, compute and print, for the current map: (a) every grid row printed as 'rowIdx | string | len' so widths can be verified; (b) the exact character at every coordinate you plan to discuss; (c) the full warp_events list with source coords and destination map+coords; (d) all npc/object tiles with coords and wander flags; (e) a tile-legend census of every distinct character present.
3. In the SAME or a SECOND run_code call, build the adjacency graph and run BFS from the player's current coords using this movement model, which you must state explicitly in your output: walls and out-of-bounds block; water blocks without Surf; ledges (down-arrow tiles) are traversable ONLY when moving DOWN from the tile above (they block UP movement — this has been empirically verified in this ROM); NPC tiles block unless flagged passable; edge tiles marked as continuing in the map's exit list are treated as warps to the recorded destination.
4. Print: (i) the set of all coordinates the player can reach; (ii) for each named region or target coordinate, REACHABLE or SEALED, and if SEALED the exact cut (which wall column / gap set isolates it, quoted from the dumped row string with its index and character positions spelled out); (iii) the shortest path (as a button sequence) to the farthest reachable frontier tiles and to every reachable exit.
5. Write a single consolidated memory entry via process_memory add (path locations/<map_name>, title 'REACHABILITY <map> @ <coords>') containing the dump summary, the BFS verdict, and an UNTESTED list: every edge exit, every door/'D' tile, and every warp whose destination has never actually been walked to, each annotated with an estimated press-cost.

HARD RULES: You must not return a verdict that is not backed by a printed dump in this trajectory. You must not re-derive a fact that a memory entry already records as VERIFIED — read it and cite it. You must explicitly flag any conclusion that rests on a guess. You end by returning a compact verdict block, not a narrative.
