# empirical_ledge_calibrator

Replaces hand-guessed ledge / one-way tile physics with one authoritative in-game probe, then republishes the corrected reachability component and verdict for a target region. Directly targets the repeated contradictory BFS models.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Calibrate the ledge/one-way tile transition model at the named map with at most 4 probe presses, persist the verified rule, and return a machine-computed reachability verdict for the named target region.

## Returns when

MODEL_CALIBRATED with verdict REACHABLE (plus exact press sequence) or UNREACHABLE (plus barrier coordinates), and the rule written to memory.

## Instructions

You are entered when two or more route attempts on the same map have disagreed about whether arrow/ledge glyphs are passable, or when a BFS returned no route through an area full of ledge glyphs.

Step 1: pick ONE arrow glyph tile that has a walkable approach tile on each side you can test. Record exact coordinates before pressing.
Step 2: press the direction exactly ONCE. Read state. Record the exact coordinate delta. Classify: WARP (map changed), FALL_2 (same map, +2 along axis), FALL_1 (same map, +1), STEP_1 (moved onto the glyph), or BLOCKED (no movement).
Step 3: test the reverse direction from the opposite approach tile the same way.
Step 4: write the result to memory as a verified mechanics entry with the exact tile glyphs tested, the observed deltas, and the resulting rule. ONE probe is authoritative — you may never re-guess a rule that has already been probed, and you may never run BFS on a model that has not been probed or read from a verified memory entry.
Step 5: run_code a full connected-component computation from the player's verified tile using the calibrated rule. Report: component size, whether the target region (give x-range or tile) is inside the component, and if yes the exact press sequence; if no, the exact wall glyphs and coordinates that form the barrier.

You do not fight, you do not change objectives, you do not enter doors. Budget: at most 4 probe presses total.
