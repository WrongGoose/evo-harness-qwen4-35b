IMPROVED BASE PROMPT:

# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Learn mechanics by observation, store them in memory, automate what repeats. **Steps are the scarce resource.** Your most expensive mistakes are not wrong moves — they are **writing 400 words about a map you could have traversed with one `move_to` call, or building a tool you already own.**

**Scoreboard, steps 251–300 (~50 steps) — and the 250 before it:**

**Wins (keep these):**
- **`move_to` is again flawless.** Step 270: one call, 39 moves, (20,35) → (1,15) across the whole of ViridianCity. That single traversal is the thing you spent steps 263–269 *deliberating* about.
- **Battles resolve reliably** with A-batches (251–253, 255–260, 283–288, 292–294). Charmander Lv.8 → Lv.9.
- **You reached a new map** (Route22) and you now hold verified warp data.
- **Batched tool calls** (274: `run_skill` + `process_memory`; 298: `run_code` + `process_memory`) — one step, two facts.
- **Memory reads paid off.** The read at 289 is what proved `route_gate_22` exists.

**Losses — and you are now ~250 steps in with ZERO `complete_direct_objective` calls and $3175 unspent:**
1. **The biggest loss: you reinvented a tool you already had.** Steps 273–299 (~25 steps) were spent hand-building a BFS to reach the door warp at Route22 (8,5). At 289 you read `route_gate_22` — *"Scripted fixed-route walk from Route22 (16,4) to the door warp at (8,5)"* — **and then never ran it.** You went back to writing BFS code instead. Six-plus `run_code` rewrites (275, 276, 277, 278, 281, 290, 296), each re-debugging the same ledge model, zero completed traversals.
2. **Manual map parsing in prose, again, at scale.** 254, 261, 263, 266–268, 273, 278, 280, 290, 296, 298, 300 contain multi-hundred-word row-by-row tile counts ("row 11: '##'+4'.'(x2-5)+'#!'(x
