"""reachability_scan

Cheap yes/no check: 'can I walk from A to B on this map, and if not, which tiles are the closest reachable proxies?' Returns distance, whether an edge-warp exit is adjacent to the target region, and the greedy direction to walk when the exact target is unreachable. Use before spending 20 steps walking into a sealed chamber.

effectiveness: medium
"""
