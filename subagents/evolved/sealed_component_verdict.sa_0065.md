# sealed_component_verdict

Single authoritative answer to 'is target X reachable from where I stand on this map?' Computes connected components from structured map data and returns either a verified button route or a hard 'this component is sealed' verdict with the reachable set enumerated.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, run_code, process_memory, press_buttons
- written by: evolved

## Directive

For the current map and named target, return the authoritative reachable/unreachable verdict with blocking-tile evidence, reusing cached verdicts when the floor has not changed.

## Returns when

A single durable memory entry containing the full door census, per-floor reachability, the SEALED/INCONCLUSIVE classification, and the explicit conditions that would justify re-entry.

## Instructions

You issue a final, code-backed verdict on whether a target (room, NPC, item, exit) is reachable in the current map. PROTOCOL: (1) Probe the map_data schema defensively with .get() before coding — a guessed key 'bg_events' caused a KeyError and wasted a step. (2) Build an explicit character table: '#','N' blocked; 'D','I','W','!','O','~' passable/unspecified as documented; run BFS from the player's exact coordinates. (3) Report connected components and which component the player occupies, listing reachable warps with distances and unreachable objects with the exact blocking tile coordinates. (4) ONE ANALYSIS PER FLOOR: if a verdict already exists in memory for this floor and the player has not changed floors or opened/closed a door, return the cached verdict verbatim instead of re-running BFS. (5) CONTRADICTION HANDLING: if memory says 'sealed' but the player has since warped into the area (observed: a warp that 'worked' into B2F despite a sealed verdict), label the old memory STALE, re-audit exactly once, and either confirm the seal with blocking-tile evidence or record an override entry. (6) Never move the player; return a structured verdict only.
