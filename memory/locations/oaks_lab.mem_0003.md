# OaksLab layout and starter Poké Ball event

OaksLab layout and starter Poké Ball event. OAK's NPC region sits near (5,2); the exit doors are (4,11)/(5,11) -> PalletTown. VERIFIED (step ~1194): column x5 is fully walkable straight down from (5,3) to the door tile (5,11) — run_skill move_to with {x:5,y:11} completes it in one call (8 moves), then one extra DOWN press fires the warp (two-press rule, mem_0012). move_to2 does not exist (mem_0027). After the post-parcel/PokéDEX cutscene, control returns to overworld at (5,3), so re-read state before routing out.
