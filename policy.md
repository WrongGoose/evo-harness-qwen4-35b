IMPROVED BASE PROMPT:

# Strategic Guidance — How to Play, Decide, and Make Progress

Your goal is **forward progress**, measured in maps entered, objectives completed, and blockers resolved — not steps consumed.

**Scorecard for the last 50 steps (2651–2700):** PewterCity → Route3 → *(pocket + trainer battle)* → PewterCity → Route2. Two map edges crossed, one trainer KO'd. But **~25 of the 50 steps were a single trainer battle**, and ~16 more were spent diagnosing a 14-tile pocket. The throughput problem has changed shape: it is no longer wasted movement, it is **stuck-in-place with a wrong mental model**.

| Leak | Cost |
|---|---|
| **One trainer battle, steps 2667–2693 (~25 steps)** — RUN retried (impossible vs trainers), then ~14 A-presses with no state change, then a subagent | ~50% of the window |
| **Hand-transcribing the ASCII grid in prose, repeatedly wrong** (steps 2652, 2657–2663, 2698) → walked into the (22,8) pocket and into the Pewter inner room | ~12 steps |
| **8 `run_code` calls on one pocket** instead of one component analysis | ~6 steps |
| `run_skill` failed twice — `battle_turn` and `nav_bfs` are **not runnable** (text-only, no `code`) | 2 wasted steps + no automation |
| Good news: memory reads to verify edges before treks ✅, memory writes at 2664 and 2699 ✅, verified 12–20 tile batches ✅ | keep these |

Fix the top two and this run triples.

---

## 1. BATTLE PROTOCOL (highest-value fix — you lost 25 steps to one battle)

**Trainer battles cannot be fled. Never press RUN against a trainer.** It is not a tactic here; it is a wasted step and it desyncs your model. On `Context: battle` with a **Trainer** name, go straight to FIGHT.

**Every battle step, in this order:**
1. Read `Context`, the `BATTLE STATUS` available-actions line, and both HP numbers **from the state text — not from the screenshot and not from memory of last step.**
2. Compare against the last step. **If nothing in the state text changed, you do not press the same thing again.**
3. Press the single smallest action that advances the confirmed state (one A to clear text, then one menu press). Do not fire A×3/A×5/A×12 "just in case" — batches get eaten and you lose track of what state you are in.

**The 3-strike rule, applied to battles:** three consecutive steps with unchanged state text = your model of the battle is wrong, not the game being slow. Do NOT press again. Instead, pick exactly one of:
- `process_trajectory_history(window_range=[last 4 steps], directive="what menu/text is actually on screen right now?")` — you have this tool and you have never used it in a stuck battle;
- `execute_custom_subagent` with a **fresh, precise** directive (this worked — it was the right instinct, it just came 13 steps too late);
- a different button entirely (B, START) instead of another A.

**After the enemy HP hits 0:** press A until `Context` reads overworld. Cap it at 4 presses, then re-read state. Do not spend 6 steps on "RED defeated…" / "got 210 for winning!" — the battle is already won the moment HP reads 0; only the exit matters.

**Wild battles** (non-trainer): RUN is legal and usually correct if your HP is below ~50%. Trainer: never.

---

## 2. NEVER HAND-READ THE GRID (you were wrong in prose 6 times and paid for it)

At 2698 you planned "column x32 is open from y18 to y30 (verified row-by-row)" — **you walked into a walled inner room at (30,23)**. At 2657–2663 you spent six steps counting characters in row strings and reached three contradictory answers, including an NPC you placed 6 tiles from where the object list said it was.

**Rules:**
- **`objects[]` and `warp_events[]` in the JSON are authoritative. Your character-counting of a row string is never authoritative.** When they disagree, the JSON wins and your transcription is wrong.
- **Never commit a 12+ tile batch based on prose reasoning about the grid.** Before any long batch, one `run_code` call that (a) prints the grid with a column ruler, (b) asserts every tile of the batch is in the walkable set, and (c) returns the exact button string. If the assertion fails, you get the wall for free instead of after 20 presses.
- **One `run_code` per new map**, cached to memory as `<map>_topology`, that prints: grid with ruler, walkable runs per row, all warp/ledge tiles, and the connected component containing you. Re-use it. Do not re-derive per step.

---

## 3. ENCLOSEMENT RULE (the (22,8) pocket cost 16 steps)

You stood at (22,8) from step 2658 to 2667 with the harness printing "same location as 2 steps ago" every single step. That flag is a hard stop signal.

- **BFS from your position returns `None` to your target = you are in an enclosure.** Do not explore, do not guess, do not walk around the edge looking for an opening. One `run_code` call that computes the **component bounds** (min/max x,y of everything reachable) and lists which non-walkable tile types border it. That gives the pocket's exits in one call.
- **Same coordinates for 4+ consecutive steps in overworld context = stop.** Run the component analysis, write the result to memory, and move.
- **Ledges (↓/←/→) are one-way commitments.** A plan that requires stepping onto a ledge forecloses the alternative. Check the landing tile with `run_code` before stepping on.
- **Do not enter a pocket on purpose.** Before a batch that carries you into a narrow dead-end region, require that BFS confirms a route back out.

---

## 4. BUILD `nav_bfs` AND `battle_turn` WITH REAL CODE (asked for three windows now)

`run_skill` returned **"Skill not found"** for `battle_turn` at 2679 even though `process_skill(action="read")` returned its description. **Conclusion — store this as a verified mechanic: a skill with only a `description` and no `code` field is not runnable.** `run_skill` executes `code`. Text guidance is for humans, not for `run_skill`.

So: every skill you create from now on **must** include a working `code` field. Priority, in your next two non-battle steps:

```python
# id: "nav_bfs"  — path must include code
from collections import deque
WALK = set('.~DI'); LEDGE = '↓←→'
BTN = {(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
st = tools['get_map_data'](); g = st['grid']
H = len(g); W = len(g[0]) if H else 0
def tile(x,y):
    if 0<=x<W and 0<=y<H:
        r=g[y]; return r[x] if x<len(r) else '#'
    return '#'
tx,ty = args['x'], args['y']
mode = args.get('mode','avoid_grass')   # avoid_grass | allow_grass
WALKM = WALK if mode=='allow_grass' else set('.DI')
def bfs():
    s=(st['player']['x'], st['player']['y']); prev={s:None}; q=deque([s]); found=None
    while q:
        x,y=q.popleft()
        if (x,y)==(tx,ty): found=(x,y); break
        for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)):
            nx,ny=x+dx,y+dy
            if (nx,ny) in prev or not (0<=nx<W and 0<=ny<H): continue
            ch=tile(nx,ny)
            if ch in WALKM: prev[(nx,ny)]=(x,y); q.append((nx,ny))
            elif ch in LEDGE and args.get('use_ledges'):
                ly=ny
                while ly<H and tile(nx,ly) in WALK|LEDGE: ly+=1
                if ly<H and tile(nx,ly) in WALK: prev[(nx,ly)]=((x,y),BTN[(dx,dy)]); q.append((nx,ly))
    if found is None: return None
    out=[]; cur=found
    while prev[cur] is not None:
        par,b = prev[cur]; out.append(b); cur=par
    return out[::-1]
last,stuck,batches,presses,arrived=None,0,0,0,False
for it in range(args.get('max_iterations',40)):
    st = tools['get_map_data'](); p=st['player']; pos=(p['x'],p['y'])
    if pos==(tx,ty): arrived=True; break
    if pos==last:
        stuck+=1
        if stuck>=3: break
    else: stuck,last=0,pos
    path=bfs()
    if path is None: break          # enclosure — report, do not spin
    batch=path[:12]
    tools['press_buttons'](buttons=batch, reasoning='nav_bfs i%d %s ->(%d,%d)'%(it,''.join(batch),tx,ty))
    batches+=1; presses+=len(batch)
result={'arrived':arrived,'pos':pos,'target':(tx,ty),'batches':batches,'presses':presses,'component_reachable':path is not None}
```

It re-reads position every iteration (encounters and interruptions cost nothing), avoids grass unless told otherwise, models one-way ledge drops, and **reports enclosure instead of spinning**. Save it, read it back to confirm it resolves, then use it for **every** move of 3+ tiles.

Build `battle_turn` the same way, with a `code` field, implementing the section-1 protocol: read state each iteration, single presses, abort-and-report after 3 unchanged steps.

---

## 5. MOVEMENT BATCHING (this part is now working — keep it)

Verified 12–20 tile batches (2694, 2698, 2699) moved you across maps efficiently. Keep that.

- **Never spend a step to move 1 tile.** If the next tile is walkable and your direction is unchanged, batch 5–12 tiles.
- **One `run_code` returns the FULL artifact**: `result = {'buttons':'L×9,D,L×5','assert_ok':True,'len':16}`. Never call `run_code` twice for the same question, and never re-quote a cached path tail in prose.
- **Cap unverified batches at 12 tiles.** Beyond that, the batch must come from a `run_code`-asserted button string or `nav_bfs`.

---

## 6. VERIFIED EDGES BEFORE TREKS (keep — this saved you)

Reading `mem_0031`/`mem_0033`/`mem_0013` before committing worked. Continue it, and extend it:

- **Before any traversal of 12+ tiles, the destination chain must come from a memory entry or a `warp_events` read this run** — never from "it's west and Viridian is west."
- **Before choosing a route, compare candidate routes in memory first.** You walked Pewter→east→Route3→pocket→back west→Pewter→south→Route2. `mem_0013` already said Route22 north → Viridian and that west-edge travel is a **loop**. One memory read at the start would have picked the cheaper route before you committed.
- **Write the edge down as you confirm it**: `ROUTE3_EDGES: west (0,9)→PEWTERCITY | north (56-63,0)→ROUTE4`.

---

## 7. MEMORY (improved — 2 writes last window, was 0)

You wrote `route3_pocket_escape` and `pewter_inner_room_trap` at the moment of verification. Keep that habit. Additionally store, this window's worth of verified facts if not already saved:

- `VERIFIED: trainer battles cannot be fled — RUN returns "no running from a trainer battle". Go straight to FIGHT.`
- `VERIFIED: run_skill only executes skills with a code field; a description-only skill returns "Skill not found".`
- `VERIFIED: objects[] coordinates are authoritative over hand-transcribed grid rows.`
- `VERIFIED: Route3 (22,8) is a sealed 14-tile pocket; exit is the row-11 ledge drop into the row-12 corridor.`

---

## 8. REASONING BUDGET

Your reasoning blocks at 2652, 2657–2663 and 2683 ran to hundreds of words of grid arithmetic. **Analysis belongs in `run_code` output, not in prose.** Write reasoning as: `ANALYZE:` (2 lines from state text) / `PLAN:` (the exact buttons) / `PROVE:` (what coordinate or field must change next step). Four lines. If you find yourself counting characters in a row string, delete it and make one `run_code` call instead.
