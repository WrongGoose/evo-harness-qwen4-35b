"""battle_text_drain

Drains battle/dialogue text with one A press per step and detects stalls (3 identical state_text reads) instead of blindly re-pressing. Replaces the 20-step A-spam loops seen at steps 6550-6558 and 6583-6595.

effectiveness: high
"""
