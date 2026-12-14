"""edge_warp_batch_walk

Executes a pre-verified segment walk (list of 'DIRECTIONxCOUNT' strings, e.g. ['LEFTx5','DOWNx7','LEFTx3','DOWNx2']) between landmark walls, always appending one insurance extra press in the final direction so two-press edge/door warps fire, then reports the resulting location/position. Built for multi-floor caves and edge-warp exits where the agent kept re-deriving the same batch by hand (steps 4066, 4073, 4079, 4100).

effectiveness: medium
"""
