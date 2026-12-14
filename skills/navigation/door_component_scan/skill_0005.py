"""door_component_scan

door_component_scan. Intended to enumerate connected components of a floor via its doors, which is exactly the analysis the agent kept re-doing by hand for MtMoon 1F/B1F/B2F and Route 4 ('sealed upper pocket' verdicts). Lowered rating: it was not invoked at any point in these 50 steps; make it emit door->destination warp pairs and per-door reachable components so a 'sealed' verdict can be confirmed in one call.

effectiveness: low
"""
