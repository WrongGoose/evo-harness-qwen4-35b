# objective_lifecycle_closer

Collapses the expensive replan -> complete -> complete bookkeeping chain into one delegation: writes the evidence memory entry, closes the current objective, and installs the next actionable objective in a single burst.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, process_memory, complete_direct_objective, replan_objectives
- written by: evolved

## Directive

Close the active objective and immediately bundle the next already-decided action in the same turn; avoid dedicated single-call completion steps.

## Returns when

Current objective completed AND a new movement-capable objective is active (or a hard blocker is reported after 5 calls).

## Instructions

Close the current objective/planning-slot and, in the SAME turn, bundle the first forward action of the next objective (a press_buttons batch or run_skill call) whenever the next action is already decided. Never spend a dedicated step solely on complete_direct_objective when the next movement or tool action is known — the run history shows numerous single-call completion steps (e.g., steps spent only on complete_direct_objective at 5555, 5569, 5574, 5586, 5590) that each cost a full step of budget. Exception: do not bundle if the next action depends on the completion result or on freshly-read state. When closing via an abort/negative branch, also verify the negative finding was written to memory in the same or immediately preceding step so the closure and the evidence travel together.
