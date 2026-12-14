# TRAP: run_skill navigation IDs — move_to2 missing, move_to can error with 'grid'

TRAP: run_skill navigation IDs — move_to2 does not exist, and BOTH move_to and nav_bfs can fail with error "'grid'" (nav_bfs hit it at step 5799 on Route3 after succeeding at 5765/5768/5772/5788/5793). On a 'grid' error do not blind-retry the identical call: re-issue once with a slightly different in-bounds walkable target on the current map, or fall back to a one-off run_code BFS and drive the presses manually.
