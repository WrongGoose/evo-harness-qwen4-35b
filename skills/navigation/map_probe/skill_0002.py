"""map_probe

One-call map truth dump: returns grid dimensions, player position, warps, objects, a ledge-aware BFS reachable set from the player, the list of walkable tiles touching each map border (candidate edge exits, grouped by edge and coordinate), and bounding boxes of every walkable region NOT reachable on foot. This directly answers 'is this pocket sealed?', 'which edges can I actually walk off of?', and 'what is the exact path to tile X' without hand-counting grid rows (the failure mode that burned 150+ steps).

effectiveness: high
"""
