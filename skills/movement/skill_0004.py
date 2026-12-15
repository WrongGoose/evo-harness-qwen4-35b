"""safe_batch_walk

Executes a button list one press at a time, pre-validating every tile against the map grid (grass/road walkable, wall/water/NPC blocked) and aborting the instant context leaves overworld. Replaces the agent's manual per-tile row-string inspection at steps 6566-6599.

effectiveness: high
"""
