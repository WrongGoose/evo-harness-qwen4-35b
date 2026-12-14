"""stale_source_inventory

Guidance skill for repeated tool-sourced hints (read_guide, signs, repeated NPCs). Re-invoke the source at most once per milestone, diff the returned text against the memory entry that already quotes it, and if it is byte-identical write a single 'NEGATIVE: source stale, do not re-read' entry and close the objective via the negative branch. Prevents the multi-step MtMoon/guide re-open loops that burned ~30 steps here with zero new evidence.

effectiveness: high
"""
