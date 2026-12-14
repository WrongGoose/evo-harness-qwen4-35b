"""door_component_scan

Flood-fills the player's reachable component (base tiles + doors, ledge-aware) and reports every warp/door in the map versus those actually reachable from here. Settles 'sealed pocket' verdicts in one machine call instead of speculative presses — exactly the MtMoon B1F/B2F dead-end evidence gathering.

effectiveness: high
"""
