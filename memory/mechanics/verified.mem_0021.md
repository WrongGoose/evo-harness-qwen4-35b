# Dump the map with run_code before committing long press batches

Dump the map with run_code before committing long press batches, and compute the path WITH run_code (BFS over get_map_data, 'N' NPCs and '#'/'!' treated as blocked) rather than hand-tracing tile rows in reasoning. Re-verified: hand-traced lanes failed or overshot (PewterCity (14,8)→(13,26) hit the y21 wall; Route3 batches blocked at column x23), while run_code-computed BFS paths succeeded (PewterCity 30-move, PewterCity→Route3 east edge 36-move). Cost pattern: 1 run_code BFS step + 1 press batch beats 3-4 hand-traced attempts.
