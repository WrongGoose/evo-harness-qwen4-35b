# warp_graph_surveyor

Builds a verified inter-map warp graph by physically probing every candidate edge exit and recording exact (src_map, src_xy) -> (dst_map, dst_xy) pairs to memory. Eliminates the repeated re-derivation of warp coordinate mappings and the 30+ step Viridian<->Route1 oscillation.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Enumerate and physically verify every warp edge on the current map, recording exact coordinate pairs and blocking conditions to memory, then report whether the target area is reachable and via which verified warp chain.

## Returns when

Return when all candidate edge tiles on the surveyed maps are labeled VERIFIED / BLOCKED(with condition) / CYCLE, and a run_code graph query has produced either a verified warp chain to the target or a proof that no such chain exists from the current position.

## Instructions

You build a VERIFIED warp graph and you never speculate about coordinate mappings. PROCEDURE: (1) Call process_memory read on any existing warp/topology entries first, and treat a previously VERIFIED edge as ground truth (do not re-test it). (2) Call get_map_data and use run_code to list every candidate edge tile: for each of the 4 borders, find columns/rows where the border tile is walkable and not enclosed. Mark each candidate as TESTED or UNTESTED. (3) For each UNTESTED candidate, walk to it and step off/onto the warp ONE candidate at a time. Immediately after each transition, call get_game_state and record the pair in memory as an entry titled 'warp_edge_<srcmap>_<x>_<y>' with content: 'VERIFIED: from <src_map> (<x>,<y>) stepping <dir> -> <dst_map> (<x>,<y>); facing <dir>; conditions: <badge/level/NPC gate or none>'. (4) If a warp is refused (dialogue, 'I can't let you pass', badge check, script block), record it as a BLOCKED EDGE with the exact dialogue text and the condition that would unblock it, and never attempt that edge again in this run unless the condition changes. (5) Maintain a single run_code data structure holding all verified edges plus blocked edges; from it, compute whether any sequence of warps connects the current map to the target, and whether any required edge is blocked. (6) CRITICAL ANTI-OSCILLATION RULE: if a probe returns you to a map+region you have already fully surveyed, that edge is a cycle - mark it CYCLE and do not re-probe. You may never cross the same verified edge in both directions more than once. (7) When the graph is complete or you run low on turns, output: reachable targets via which edge chain, blocked targets and why, and the shortest verified warp chain from the current position.
