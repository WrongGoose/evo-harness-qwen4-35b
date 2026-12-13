# VERIFIED step 2259-2261: stepping onto a ↓ ledge does NOT change map — no warp, no new floor

At Route3 (57,7) the row-7 ↓ tiles (x56-58) were stepped on from above and the agent simply repositioned to (57,8) in the SAME map. Same for walking back UP over them. Do NOT expect ledge tiles to trigger a floor/map warp or to be impassable from below — model them as normal walkable tiles for within-map travel. Cost: ~6 wasted steps searching for a non-existent MtMoon warp at Route3 east end. Ledges only matter for blocking upward return movement, never as map transitions.
