"""battle_run_deterministic

Deterministic Gen1 'escape a low-value wild battle' routine: advances intro text with A until the action menu is live, then DOWN -> RIGHT -> A (FIGHT -> ITEM -> RUN -> confirm) to escape, then drains the 'Got away safely!' text and verifies the context returned to overworld. Use whenever the encounter is an obstacle rather than a goal (over-leveled party, no XP value).

effectiveness: high
"""
