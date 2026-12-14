"""ledge_bfs_pilot

Ledge-aware, NPC/sign-avoiding BFS path executor. Computes a flat key sequence from the player's ACTUAL position to one or more target tiles, honoring Gen1 '↓'/'↑'/'←'/'→' ledge rules, then presses in chunks, drains any wild battle with pure-A batches, and re-derives from the post-battle position. Replaces 13 hand-written run_code BFS scripts.

effectiveness: high
"""
