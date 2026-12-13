# PalletTown layout

PalletTown layout: Red's House (north-west), Oak's Lab (north-east/center), player's and rival's houses. South row 17 has open tiles only at x2 and x3. OBSERVED (step ~1197-1200): a single DOWN press at (2,17), then RIGHT to (3,17), then DOWN again did NOT change location, even though the movement preview reported the tile below as walkable. Edge tiles here are unreliable: apply the two-press warp pattern (mem_0012) and re-check the verified chain in locations/map_chain (route_chain_verified) before spending more presses; do not assume the south edge is the Route 1 exit.
