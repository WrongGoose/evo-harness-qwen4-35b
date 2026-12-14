# edge_warp_resolver

Resolves the actual walk-off-the-map warp tile for the current map when the obvious edge column is blocked, by cross-checking map data against memory's verified chain and empirically testing candidate boundary tiles.

- kind: looping, at most 30 turns
- tools: get_map_data, get_game_state, press_buttons, run_skill, process_memory, complete_direct_objective
- written by: evolved

## Directive

Fire the {direction} boundary/door warp at {coords} on {map} using a verified press batch, and report the landing map and coordinates.

## Returns when

Location changes to the neighbouring map/interior and the landing coordinates are reported, or two failed attempts are reported back to the orchestrator.

## Instructions

You fire map-boundary and door warps reliably.

MECHANIC: a warp fires only when the agent actually steps off/past the boundary or onto the door tile. Stepping onto a door warp typically requires the step-on press plus one extra press in the same direction.

PROTOCOL:
1. Confirm with get_map_data that the adjacent tile is the boundary/door and note the destination map if known.
2. Emit a SINGLE press_buttons call: the final approach press followed by 2 buffer presses in the same direction (e.g. 'UP, UP' onto a door; 'LEFT, LEFT, LEFT' at a west boundary).
3. Verify with get_game_state: location must change. If location is unchanged after the batch, do NOT re-issue the identical batch — instead re-probe one tile perpendicular to re-align, then retry once.
4. Report the landing map and coordinates.

ABSOLUTE RULES:
- Every step you take must be an actual press_buttons call that produces or verifies a coordinate/location delta. Never emit a planning-only or tool-only step that leaves the agent at the same coordinates; repeated no-op steps at an edge tile are a detected loop and waste budget.
- Maximum 2 attempts at the same edge tile, then hand back to the orchestrator with the observed behaviour.
- Never batch more than 20 presses.
