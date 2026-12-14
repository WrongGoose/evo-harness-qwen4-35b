# TRAP: movement preview marks ↓ ledge tiles WALKABLE for UP moves; the game blocks them

The per-step movement preview is not ledge-aware: at Route3 (22,8) it printed UP (22,7) [↓ ledge] = WALKABLE four times in a row, yet every UP batch was fully absorbed (steps 5271-5276). Actual physics remain strict one-way — ↓ is enterable only while moving DOWN (agrees with mem_0055/mem_0018). Rule: for any '↓' target tile, treat the preview as untrusted; spend one single press and read the coordinate delta before committing to a multi-press batch. Only trust the preview for '.'/'#' tiles.
