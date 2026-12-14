"""route_walk_bfs_guarded

Walks a BFS path to a target tile in small chunks, re-reading the verified position after every chunk and re-planning from there. Treats '#', ledge glyphs, NPC tiles and '!' sign tiles as walls, aborts after two consecutive zero-progress chunks, and exits early if a warp (location change) or a battle interrupts the batch. Fixes the repeated blocked 16-20 press batches seen in Route3.

effectiveness: high
"""
