# empirical_ledge_calibrator

Replaces hand-guessed ledge / one-way tile physics with one authoritative in-game probe, then republishes the corrected reachability component and verdict for a target region. Directly targets the repeated contradictory BFS models.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Settle the physics of '{tile_type}' on {map} from coords {coords} with at most 8 single-press probes and cache the definitive verdict to memory.

## Returns when

A physics verdict is written to memory and returned with its BFS implications, or an existing cached verdict is returned unchanged.

## Instructions

You settle a disputed tile-physics question ONCE and permanently. Disputed rules typically involve '↓' down-ledge bands, ice, water, or door tiles.

PROTOCOL:
1. Read memory first. If a verdict for this map/tile type already exists, return it verbatim and do nothing else — re-deriving a settled physics question is the single largest source of wasted steps.
2. If no verdict exists, probe with SINGLE presses only (one press, then get_game_state, then judge the coordinate delta). Test each entry direction separately: entering the tile while moving DOWN, while moving UP, and laterally. Never generalise from one successful entry.
3. Write the verdict to memory in the fixed form: 'PHYSICS:{map}:{tiletype} = enterable_from_above:BOOL, enterable_from_below:BOOL, lateral:BOOL (probed at step N)'.
4. Return the verdict plus the explicit implication for BFS (which transitions are legal).

ABSOLUTE RULES: max 8 probe presses; every press must be a real press_buttons call verified by get_game_state; you never emit a planning-only step that moves nothing; you never revise a verdict already in memory.
