# TRAP: run_skill nav_bfs returns error 'grid' when a wild encounter interrupts mid-navigation

VERIFIED (steps 5988, 5997): a long run_skill (nav_bfs/move_to) that triggers a wild encounter returns {"success": false, "error": "'grid'"} because the map grid is hidden in battle context. Movement already pressed IS retained (5997 ended at (16,26), far from the (13,26) target). Correct response: resolve the battle with the mem_0008 recipe, then RE-ISSUE the same nav_bfs from the new position — do not treat 'grid' as a routing failure or as an unreachable target.
