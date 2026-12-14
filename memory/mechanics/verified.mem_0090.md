# TRAP: long sign/NPC text is multi-screen, not a dialogue lock

The Pewter 'Trainer Tips' sign (19,29) prints ~4 screens of text; each single A advances exactly one screen. Steps 4888-4896 wasted ~9 presses escalating (A x9, B x3, START/B, walk) while the text was in fact still advancing. RULE: while Context=dialogue, compare the visible text between steps - if ANY character changed, the lock does NOT exist; keep single-A draining (1 press per step) instead of escalating to B/START/movement.
