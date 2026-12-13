# TRAP: movement batches are absorbed by NPC/trainer adjacency

Verified twice on Route3 (tile (24,6) Youngster, tile (33,9) Cooltrainer): a multi-tile press_buttons batch that walks adjacent to an NPC fires their dialogue/battle and SILENTLY CONSUMES the remaining inputs, so the batch lands short and looks like a wall. Fix: keep batches to 1-3 tiles while any trainer is within one tile of the path, then re-read Context before re-batching. Corollary: after clearing a dialogue/battle, re-issue the interrupted movement — do not assume it happened.
