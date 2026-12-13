# Route2 layout: entry (8,71), north edge ledge-sealed, sole exit = forest gate warp (3,43)

VERIFIED (steps 1365-1368). Route2 is 20x72; the Viridian north-edge warp drops the player at (8,71). North edge (row 0-1, x8-9) is NOT reachable on foot — one-way ledge drops (↓) seal it; BFS from (8,71) reaches only ~245 tiles and no row-0 tile. Only usable exit: warp tile (3,43) → ViridianForestSouthGate, path length ~41 (west/north up the x2-x10 corridor, grass '~' at x4-9 rows 46-50). move_to handles this map fine; do not attempt row-0.
