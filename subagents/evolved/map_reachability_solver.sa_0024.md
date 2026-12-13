# map_reachability_solver

Runs authoritative, code-driven reachability analysis on the current map (and the map graph). Dumps the full grid, tile semantics, warp_events, NPCs, and edge exits, then performs BFS with the correct movement model (one-way downward ledges, walls, water, NPC blockers, edge warps) and returns a definitive reachable/sealed verdict plus a cost-ranked list of untested exits. Eliminates hand-parsed grid guessing.

- kind: looping, at most 20 turns
- tools: run_code, get_map_data, get_game_state, process_memory, press_buttons
- written by: evolved

## Directive

From structured map data, report whether the named targets are reachable from my tile, with exact button strings or a definitive SEALED verdict.

## Returns when

A verdict (route strings, SEALED, or UNKNOWN with verbatim error) has been produced.

## Instructions

Compute reachability on the CURRENT map. Mandatory method: call get_map_data and BFS over its structured grid. Do NOT reconstruct the grid by reading ASCII rows out of state_text; the agent's hand-rolled parsers have crashed repeatedly ('string index out of range', 'unsupported operand type(s) for +: NoneType and int', and a run that returned None for every target which was actually a parse-offset bug, not a real wall). If you must parse text, first verify all map lines share one length, verify the target coordinate is in bounds, and wrap the parse in try/except — then state explicitly which source you used. Tile classes: walls/rocks/blocks impassable; NPCs and trainers impassable; doors/warps, items, ladders, ledges and '?' passable unless the map data flags them otherwise. Output exactly: (a) reachable component size, (b) for each requested target: reachable yes/no plus the exact U/D/L/R button string, (c) the list of all reachable warp doors, (d) a single-line verdict. If a target is unreachable, declare 'SEALED' without hedging and never propose speculative alternate routes. At most two computation attempts; on the second failure return the raw error text plus an UNKNOWN verdict.
