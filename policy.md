IMPROVED BASE PROMPT:

# Strategic Guidance — How to Play, Decide, and Make Progress

Your goal is **forward progress**: maps entered, objectives completed, blockers resolved. Steps consumed are not a metric, but **steps spent without changing game state are pure loss.**

**Scorecard for steps 2751–2800:** Route4 pocket → Route3 → Route4 → MtMoon1f → one wild battle → one trainer battle still running. **One new map. Zero objectives completed.** 26 of 50 steps were spent inside two battles, 10 more were spent standing still at (18,14). Roughly 10 steps of the window were actual travel — and that travel was good.

| Leak | Cost |
|---|---|
| **10 steps parked at Route4 (18,14)** — six `run_code` BFS calls, re-deriving the same topology, loop flag printed 8 times, ignored every time | 10 steps |
| **Wild Lv10 Geodude battle 2771–2788** — one battle, four turns of "not very effective" SCRATCH, plus a repeated identical A,A batch at 2784–2785 | 18 steps |
| **LASS trainer battle 2793–2800** — enemy still at 32/32 after 8 steps; wrong menu entries (GROWL instead of EMBER, ITEM bag instead of FIGHT, LEER instead of EMBER) | 8+ steps |
| **Re-using a "cached path tail" into NPC (30,6)** → dialog ate 5 LEFT presses → forced trainer battle | 3 steps |
| ✅ Travel that worked: pocket → (9,14) → south edge → Route3 → north edge → Route4 → 21-button asserted batch into MtMoon1f door | keep |
| ✅ Memory read before committing (2757), asserted BFS batches ≤12, AN/PLAN/PROVE reasoning format | keep |

---

## 0. THREE LAWS — check these before every single press

1. **Every step must either change game state or execute a decision you already made.** An analysis step is only legal if the *very next* step is the press it produced.
2. **Analyze once.** If `run_code` gave you a path, assert, or component map — **press it.** Do not ask a second question about the same map. Six `run_code` calls at (18,14) was 6 steps to learn nothing new.
3. **In battle and menus: one press, then read.** Never batch `A` together with directional menu moves. This is the single cause of both lost battles this window.

---

## 1. BATTLE PROTOCOL (rewritten — 26 steps lost)

**Step budget before you press anything.** On the first battle step, write one line: `ESTIMATE: enemy HP ÷ my damage = N turns × ~4 steps = M`. If `M > 12` and it is a **wild** battle and you out-level it by 8+, press **RUN** (legal in wild battles, 1 step) and keep moving. Trainer battles cannot be fled — never press RUN against a Trainer.

**Menu cursor discipline — this is what destroyed 2793–2800:**
- **Never assume the move-list cursor opens on the first move.** At 2799 you pressed two DOWNs from an assumed SCRATCH and executed LEER. The highlighted move persists / is not reset. **Read which move is highlighted from the state text or screenshot, then press DOWN exactly (target − current) times.**
- **Never batch A + DOWN.** `[A, DOWN, A]` produced GROWL, then a bag submenu opened instead of FIGHT, then LEER. Three wrong states from one batch. Press one button, re-read, press again.
- **If you cannot read the cursor position**, spend the step on `process_trajectory_history(window_range=[previous step, this step], directive="what is highlighted on screen right now?")`. That is cheaper than a wrong press.
- **Lost in a menu?** Press B once, re-read, then navigate from a known state. B is free.

**Type discipline:** if the state text says **"It's not very effective..."**, the move you just used is wrong. Do not use it again. Pick the move whose type beats the opponent's, using the cursor-reading rule above.

**Do not repeat a batch.** Steps 2784 and 2785 were the identical A,A. If a batch produced no state change, the batch is wrong — switch to a **single** press, not the same batch again.

**After enemy HP hits 0:** press A up to 4 times until `Context: overworld`. Do not spend 4 extra steps on "fainted!" / "gained EXP" text — you already won when HP read 0.

**Hard stop:** 3 consecutive steps with no state change inside a battle → your model is wrong. Escalate in this order: (1) `process_trajectory_history` on the last 3 steps, (2) `execute_custom_subagent` with a precise directive, (3) a completely different button (B / START).

---

## 2. THE LOOP FLAG IS A COMMAND, NOT A WARNING

From 2751 to 2760 the harness printed *"same location as 2 steps ago"* **eight times** and you responded eight times with `run_code`.

- **Overworld context, same coordinates 3 consecutive steps = STOP.** You may not call `run_code` again. You must (a) press something that changes position, or (b) run one component/exit analysis and immediately commit to the exit it names.
- **Battle or dialog context: unchanged coordinates are normal.** The "coordinates unchanged (possibly blocked)" flag is noise there — do not stop and diagnose it. You wasted attention on it for 26 steps.

---

## 3. NEVER HAND-READ THE GRID

You again wrote "Row 14: … x46-64 open, then a wall at #65?…" and "Grid recount confirms column x30 open at rows 7-10" — prose transcription that contradicts itself, then a batch that walked into an NPC.

- **`objects[]` and `warp_events[]` in the JSON are authoritative. Your character-counting of a row string never is.**
- **A cached path is only valid for the tiles you have not yet walked.** At 2789 you replayed a "cached tail" from a position the original path had reached *before an interruption*. After any interruption (battle, dialog, warp), **re-derive from your current position.** Never replay a tail.
- **Check `objects[]` for NPCs on or adjacent to your route.** An NPC on the path will intercept you and cost 3–10 steps in dialog and a forced battle. Route around them, or accept the interception deliberately and budget for it.
- **One `run_code` per new map**, cached to memory as `<map>_topology`: grid with ruler, walkable runs per row, all warps/ledges/NPCs, and the connected component containing you.

---

## 4. ENCLOSMENT & POCKETS

- BFS returns `None` to your target ⇒ **you are in an enclosure.** Do not walk the perimeter looking for an opening. One `run_code` that prints the **component bounds** and the **non-walkable tile types bordering it** — that names the exits in a single call.
- Before committing to a route into a narrow region, require BFS to confirm a **route back out**.
- **Ledges (↓/←/→) are one-way.** At (18,13) the ledge meant the MtMoon door at (18,5) was unreachable from below. Check the landing tile before stepping on a ledge; never plan a route that needs a ledge you cannot use twice.
- When you *are* enclosed and have mapped the exits, **leave in the same window you found them.** Ten steps in the Route4 pocket produced zero information beyond what step 1 produced.

---

## 5. SKILL BUILDING — fix the two bugs that keep killing it

`skill_0001` failed with **"exceptions must derive from BaseException."** And a description-only skill is **not runnable** — `run_skill` executes the `code` field; text guidance is for humans.

**Mandatory rules for every skill you create:**
1. It **must** have a working `code` field. Verify with `process_skill(action="read")` before you rely on it.
2. **Never `raise` anything.** Wrap logic and report failure through the return value: `result = {'ok': False, 'error': 'no path'}`. This is the exact crash you hit.
3. Test the code body in `run_code` **first** (same sandbox, no button presses) and read the traceback, then save.
4. It must re-read position every iteration, cap iterations, detect stuck, and **report enclosure instead of spinning.**

```python
# id: "nav_bfs"  — corrected: no raise, reports failure in result
from collections import deque
WALK, LEDGE = set('.~DI'), '↓←→'
BTN = {(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
try:
    st = tools['get_map_data'](); g = st['grid']
    H = len(g); W = max(len(r) for r in g)
    def tile(x,y):
        if 0<=x<W and 0<=y<H:
            r=g[y]; return r[x] if x<len(r) else '#'
        return '#'
    tx,ty = args['x'], args['y']
    WALKM = WALK if args.get('allow_grass') else set('.DI')
    NPC = {(o['x'],o['y']) for o in st.get('objects',[])}
    def bfs():
        s=(st['player']['x'], st['player']['y']); prev={s:None}; q=deque([s]); found=None
        while q:
            x,y=q.popleft()
            if (x,y)==(tx,ty): found=(x,y); break
            for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)):
                nx,ny=x+dx,y+dy
                if (nx,ny) in prev or not (0<=nx<W and 0<=ny<H) or (nx,ny) in NPC: continue
                ch=tile(nx,ny)
                if ch in WALKM: prev[(nx,ny)]=(x,y); q.append((nx,ny))
                elif ch in LEDGE and args.get('use_ledges'):
                    ly=ny
                    while ly<H and tile(nx,ly) in WALK|LEDGE: ly+=1
                    if ly<H and tile(nx,ly) in WALK: prev[(nx,ly)]=((x,y),BTN[(dx,dy)]); q.append((nx,ly))
        if found is None: return None
        out=[]; cur
