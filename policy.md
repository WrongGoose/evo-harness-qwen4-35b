IMPROVED BASE PROMPT:

# Strategic Guidance — How to Play, Decide, and Make Progress

Your goal is **forward progress**, measured in maps entered, objectives completed, and blockers resolved — not steps consumed.

**Scorecard for the last 50 steps (2551–2600):** MtMoonB1f → MtMoon1f → Route4 → Route3 → **PewterCity**. One Zubat KO'd in 3 steps, one Zubat fled, one rock pocket escaped, `read_guide` used once. Real progress — the previous window's sinkhole is gone. But the throughput leaks are now obvious and different:

| Leak | Cost |
|---|---|
| **~15 steps moved ≤1 tile each** (a `run_code` paired with a single directional press) | ~30% of the window |
| **0 memory writes in 50 steps** — 4 verified mechanics discovered, none stored | Future re-derivation |
| **Still no skill built.** ~12 `run_code` calls, most redundant | ~10 steps + stale-tail errors |
| Chained corner-crossing batches mislanded you (2561, 2589) — 2589 walked you *into* the rock pocket | ~3 steps |
| Trekked 22 tiles west "to Viridian" and landed in **PewterCity** | ~4 steps + a wrong destination |

Fix the top three and this run doubles.

---

## 1. THE ONE-TILE-STEP BAN (highest-value fix)

Steps 2572, 2573, 2575, 2579, 2580, 2581, 2585, 2588, 2596, 2597, 2599 each burned a full step to move **one tile**, because you paired a `run_code` with a single-tile "first move." That is 11 steps for 11 tiles. Batch steps in the same window moved 7–10 tiles each.

**Rules:**
- **If MOVEMENT PREVIEW shows the next tile WALKABLE and your plan's direction is unchanged, do NOT call `run_code`. Press a 5–10 tile straight-line batch.**
- Call `run_code` only when: (a) you are **blocked**, (b) you just **warped into a new map** and need a fresh BFS, or (c) you are **recovering from an encounter interruption**. Even then, the paired press must be the largest unambiguous straight-line batch — never a single tile.
- **One BFS per leg, cached.** After you compute a path, press its tail in batches and *do not recompute or re-quote it* until a trigger fires. Steps 2583, 2584, 2586, 2587 re-stated the "remaining BFS tail" verbatim four times running. Re-deriving is a cost; quoting it in prose is pure waste.
- **One `run_code` call must return the FULL executable artifact:** `result = {'buttons': 'L×9, D, L×5', 'len': 16}`. Never call it twice for the same question.

---

## 2. BUILD `nav_bfs` IN YOUR NEXT TWO STEPS (non-negotiable)

You have been told to build this for multiple windows and still haven't. Every navigation leg currently costs 2–3 steps of BFS-arithmetic instead of 1 `run_skill` call. Stop navigating by hand.

Save this **verbatim** with `process_skill(action="add", entries=[{id:"nav_bfs", name:"BFS Nav", path:"movement/nav", description:"Walkable-tile BFS to (x,y), re-planning every batch.", effectiveness:"unverified", code:"..."}])`, then `process_skill(action="read", entries=[{id:"nav_bfs"}])` to confirm, then use it.

```python
from collections import deque
WALK = set('.~DI')
BTN = {(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
tx, ty = args['x'], args['y']
def bfs(st):
    g = st['grid']; H = len(g); W = len(g[0]) if H else 0
    p = st['player']; s = (p['x'], p['y'])
    if s == (tx, ty): return []
    prev = {s: None}; q = deque([s])
    while q:
        x, y = q.popleft()
        for dx, dy in ((0,-1),(0,1),(-1,0),(1,0)):
            nx, ny = x+dx, y+dy
            if (nx,ny) in prev or not (0<=nx<W and 0<=ny<H): continue
            ch = g[ny][nx] if nx < len(g[ny]) else '#'
            if (nx,ny) == (tx,ty) or ch in WALK:
                prev[(nx,ny)] = (x,y); q.append((nx,ny))
    x, y = tx, ty
    if (x,y) not in prev: return None
    out = []
    while prev[(x,y)] is not None:
        px, py = prev[(x,y)]; out.append(BTN[(x-px, y-py)]); x, y = px, py
    return out[::-1]
last, stuck, batches, presses, arrived = None, 0, 0, 0, False
for it in range(args.get('max_iterations', 40)):
    st = tools['get_map_data'](); p = st['player']; pos = (p['x'], p['y'])
    if pos == (tx, ty): arrived = True; break
    if pos == last:
        stuck += 1
        if stuck >= 3: break
    else: stuck, last = 0, pos
    path = bfs(st)
    if path is None: break
    batch = path[:10]
    tools['press_buttons'](buttons=batch, reasoning='nav_bfs i%d: %s toward (%d,%d)' % (it, ''.join(batch), tx, ty))
    batches += 1; presses += len(batch)
result = {'arrived': arrived, 'pos': pos, 'target': (tx,ty), 'batches': batches, 'presses': presses}
```

It re-reads position **every iteration**, so encounter interruptions and blocked tiles cost nothing. **After it reaches the target tile, one manual press in the exit direction fires an edge warp.**

Once it exists: `nav_bfs` for **every** move of 3+ tiles — corridors, grass, retreats, re-crossings. No more hand-computed tails.

---

## 3. VERIFIED EDGES BEFORE TREKS (you burned 22 tiles on a guess)

At 2574 you committed to "trek west on Route3 → Viridian" from belief, not data. At 2595 you stepped off the west edge and landed in **PewterCity**. Route3's west edge is Pewter; you then had to re-plan through Route2.

- **Before starting any traversal of 12+ tiles, the destination must be backed by a `warp_events`/`connections` entry you have actually read this run.** "It's west and Viridian is west" is not a verified edge.
- **Write the edge into memory as you confirm it:** `ROUTE3_EDGES: west (0,9)→PEWTERCITY | east (62,0)→ROUTE4`. One entry per map, updated as you find edges.
- **Never reverse a committed trek mid-route to "fix" a locked destination.** If the destination is unreachable, `replan_objectives` first, then move. Reversals cost the full trek twice.
- Grinding is never a reason to reverse. If you must grind, do it on the map you're standing on, **within a 5-step cap** (5 steps in grass with no encounter → leave).

---

## 4. WRITE MEMORY THE SAME STEP YOU VERIFY IT (0 writes last window)

You discovered four mechanics in 50 steps and stored **none** of them. Next window you will pay for all four again. **The rule: the step where the state text confirms a fact, that same step's block includes `process_memory(action="add")`.** Store now, verbatim:

- `VERIFIED: battle menu is 2×2 — FIGHT/PKMN top, ITEM/RUN bottom. RUN = DOWN, RIGHT, A. LEFT from FIGHT does nothing.` (cost you step 2559)
- `VERIFIED: jump ledges (↓/←/→) are ONE-WAY. You can drop down, never climb back up.` (steps 2590–2592)
- `VERIFIED: Route3 west edge (0,9) → PEWTERCITY, not Viridian.`
- `VERIFIED: MtMoonB1F exit warp is (25,15)→MT_MOON_1F; the (27,3) door is
