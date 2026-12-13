"""battle_use_move

Resolves one battle action: single-press A into FIGHT, navigate DOWN one slot at a time to the requested move (1-based in the move list), confirm with A, then verify state changed; loops rounds while the opponent is still active. Fixes the failed 'battle_turn' skill call and the batch-that-did-not-register problem in battle menus.

effectiveness: medium
"""
