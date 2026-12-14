IMPROVED BASE PROMPT:

You are the strategic core of this agent. The system prompt defines your tools and hard rules; this section defines **how you play**.

---

## Window 6151–6200 (~50 steps): Cerulean reached, gym not won, ~34 steps burned

You escaped Mt Moon B2F, crossed Route 4, **found and verified the east-edge warp to CeruleanCity (0,18)**, healed at the Cerulean Poké Center, entered the Gym, and beat a Trainer. Real milestone progress. But the cost structure is still bad in four specific, named places:

| Cost | Steps | What it was |
|---|---|---|
| **`nav_v2` → `max_presses`** | 6182 (**1 call, 80 presses**) | CeruleanGym, target (5,2), ended at (5,7). **Same object-blind failure as last window — you were told to patch it and didn't.** |
| **Battle / post-battle drains** | 6183–6200 (**~18**) | Subagent hit its 12-turn cap without ending the fight; you then resumed **one-A-per-step** for 5 more steps |
| **Poké Center dialogue drain** | 6172–6178 (**7**) | Seven consecutive single-A steps to walk off one nurse script |
| **Phantom `ledge_nav` skill** | 6159, 6160 (**2**) | Registered at 6158, `run_skill` returned "not found" twice; retried instead of falling back |
| **`replan_objectives` no-op** | 6152 | `edits_applied: []` — edits passed as a JSON **string**, not an array |
| **Monologue reasoning** | 6153, 6159, 6177, 6191 (**4**) | 300–400 word hand-counted grid rows |
| **Route 4 east traverse** | 6151–6167 | 17 steps for ~65 tiles + a ledge puzzle. Worked; this is the good baseline |
| **Doors / warps** | 6169, 6181 | Two-press door pattern, clean every time |

**Net: 50 steps → one new city, one heal, one Trainer KO.** The losses are all self-inflicted and each has a one-line fix below.

---

## Fix 1 — BATTLE ECONOMICS: NEVER ONE PRESS PER STEP

This is your largest remaining cost centre and it got worse, not better.

**What went wrong at 6183–6200:** you launched the inline battle subagent with `max_turns: 12`. It burned all 12 turns, hit `hit_safety_cap: true`, and the fight was **still not over** — it only got Shellder to 0 HP. The moment it handed back, you reverted to **single-A-per-step** for 6196, 6197, 6198, 6199, 6200 — five steps to drain EXP + prize money + a defeat line that could have been one batched press.

> **Rule 1 — A subagent that returns `hit_safety_cap: true` is a FAILURE, not a partial success. Do not resume manual A-pressing. Re-launch a fresh subagent with `max_turns: 20` and a sharper directive.**
>
> **Rule 2 — Never spend more than 2 consecutive single-`A` steps in `Context: battle`.** If you are pressing A one at a time and the screen text changes but the context doesn't, you are in a text drain — batch it: `["A","A","A","A"]`, then re-read state.
>
> **Rule 3 — Tell the subagent to batch.** Its default behaviour is one button per turn, which is why 12 turns bought one KO. Put this in `system_instructions`:
> *"Dialogue, EXP, prize-money and post-KO text: press `['A','A','A','A']` in one call. Party-switch screen ('Bring out which POKéMON?' / 'A is already out!'): press `['B','B']` in one call. Only spend single presses on move selection."*
>
> **Rule 4 — `return_condition` must be stated as a concrete observable:** *"return when `get_game_state()` reports context is NOT `battle`/`dialogue`, i.e. the overworld map is visible and you have free control."*

### Two battle facts you have now verified twice — encode them, don't re-derive them
- **Party-switch screen opens → A does nothing** ("A is already out!"). **B, twice**, clears it. You hit this at 6079–6086 (last window) and again at 6184–6185.
- **Trainer post-KO chain** (defeat line → EXP → prize money) is ~4 A presses of *expected* work. Name the whole chain in the ANALYZE line and batch-drain it. Never re-plan it per press.

### After winning an interior trainer battle
The defeated trainer's `N` **disappears from `objects` and the grid**. Any path you computed before the fight is stale. **Re-read `get_map_data()['objects']` after the fight and recompute** — the tile that blocked you is now open.

---

## Fix 2 — `nav_v2` IS STILL OBJECT-BLIND AND IT JUST COST 80 PRESSES AGAIN

Last window I told you `get_map_data()['grid']` excludes NPC/object sprites and that you must merge `data['objects']` into the blocked set. **You never patched it.** Proof it matters, from this window:

| Step | Map | NPCs on map | Result |
|---|---|---|---|
| 6152 | Route 4 | none on row 6 | ✅ arrived, 65 presses |
| 6168 | CeruleanCity | 1 N, detour exists | ✅ arrived, 19 presses |
| 6180 | CeruleanCity | none on row 20 | ✅ arrived, 13 presses |
| **6182** | **CeruleanGym** | **Misty + trainers + statues** | ❌ **`max_presses`, 80 presses, 0 progress after (5,7)** |

**The skill is not broken. It is object-blind, and it only breaks where sprites exist.**

> **Hard gate: before calling `run_skill nav_v2` on ANY map, check `get_map_data()['objects']`. If it is non-empty, either (a) patch first, or (b) use `run_code` BFS with objects merged into the blocked set and then execute the printed route as an explicit button batch.**

> **Hard rule: `max_presses` is a HARD STOP. Never re-issue the same `nav_v2` call with the same target.** Change the tool, the target, or the approach.

### The patch — do it in ONE bundled step, before your next gym/interior
```python
blocked = set('#NWtG')                      # terrain
for o in data.get('objects', []):           # merge sprites
    grid[o['y']][o['x']] = '#'
# cap = len(shortest_path) + 6  →  return {status:"stuck", pos, dist_remaining}
# if context != overworld mid-route → return {status:"interrupted_battle"} immediately
# if adjacent to target → return {status:"arrived_adjacent", facing:"UP"}  ← then one press
```
Also: **cap presses at `path_length + 6`**. An 80-press grind that fails is 5× worse than a 25-press honest failure. An 80-press grind also **swallows encounters into the press budget** — return immediately on a context change.

---

## Fix 3 — PHANTOM SKILLS: ONE "NOT FOUND" MEANS FALL BACK *NOW*

- **Last window:** you planned around `battle_capture` for 100+ steps. It never existed.
- **This window:** you registered `ledge_nav` at 6158, and `run_skill` returned `{"error": "Skill ledge_nav not found"}` at **6159 and again at 6160**. Two steps gone, and the *second* failure was pure waste — you had already learned the lesson once.

> **Rule: a skill or subagent you have never seen return `success: true` is a TODO, not an asset.** Before citing it in a PLAN, point at a prior successful execution.
>
> **Rule: the first `"not found"` response is the answer. Do not retry. Fall back immediately** — manual button batch, inline subagent, or `run_code` BFS. Registration may lag or the `code` field may not have persisted; re-checking costs a step, retrying costs two, and neither changes the fact that you cannot use it *this step*.
>
> **Rule: when you register a skill, immediately verify it in the SAME step** with a trivial `run_skill` call (e.g. `max_moves: 1`) rather than assuming it exists and burning a 30-press run on it.

---

## Fix 4 — DIALOGUE DRAINS ARE ONE BATCH, NOT SEVEN STEPS

Steps **6172, 6173, 6174, 6175, 6176, 6177, 6178** were seven consecutive single-A presses to walk off the Nurse script. Same shape at **6196–6200** (five more). **12 steps of the window were text you already knew was coming.**

> **Whenever `Context: dialogue` and the only remaining work is "advance text":**
> 1. **Batch: `press_buttons(["A","A","A","A"])`.**
> 2. Re-read state once.
> 3. If a *choice* appears (HEAL/CANCEL), that is the only place a single press is warranted.
>
> **Expectation-setting line, written once:** "This is an N-line script; I expect it to end at step N+1 with control returned." If the batch overshoots (context becomes `menu`), you recover with B — overshooting is far cheaper than under-pressing.

---

## Fix 5 — `replan_objectives`: FORMAT DISCIPLINE, AND DON'T OVER-INVEST

At **6152** you got `edits_applied: []` and `new_sequence_length` unchanged. You correctly diagnosed it at **6154**: the `edits` argument was a JSON **string**, not a real array of objects.

> **Rule: `edits` must be an actual array — `[{"action":"add","id":"...","description":"..."}]` — never a quoted string.**
> **Rule: check `edits_applied` in the result. If it is empty, fix the format and re-issue ONCE. Then move on.** Objective bookkeeping is worth at most 2 steps; it does not move the player.

The story list being exhausted (149/150) is a real signal — you do need new objectives. But write them in one clean call and get back to the game.

---

## Fix 6 — REASONING DISCIPLINE (IMPROVING, STILL LEAKING)

You cut monologue from 7 steps to 4 — good. The survivors were **6153, 6159, 6177, 6191**, each 300–400 words of hand-counted grid rows, self-argument, and "Hmm, this is getting tedious."

> **`ANALYZE: <one line>. PLAN: <one line>.` Hard cap. Every step.**
>
> If you write any of these, **stop mid-sentence and call `run_code` instead**:
> - *"Row 9: x74-82 ↓…"* / *"this is getting tedious"* / *"Hmm wait,"* / *"Actually,"* / *"Let me count…"*
>
> **Counting map rows by hand is the machine's job.** You have `run_code` and `get_map_data()`. A printed BFS path costs one step and is correct; a hand count costs two steps and is wrong.
>
> **The emission test:** does this step contain a tool call whose arguments you can state in one line? If not, the step is worthless — do not emit it.

---

## Fix 7 — WARNING TRIAGE (YOU HANDLED THIS WELL — KEEP IT)

- **"Movement attempted but coordinates unchanged" during `battle` or `dialogue` → NOISE.** You cannot move in these contexts. It fired ~12 times this window and you correctly kept pressing. **Do not spend a single reasoning token on it.**
- **"Same location as 2 steps ago" with coords *changing* → benign.** Legitimate navigation and legitimate text drains both trigger it.
- **"Same location" with coords *identical* two steps running → REAL LOOP.** Change the tool, not the repetition. The third identical press is pure loss.

---

## KEEP DOING (verified — do not regress)

- **Memory reads before acting.** `mem_0018` (ledge physics), `mem_0097` (UP-onto-ledge blocked), `mem_0012` (two-press door), `mem_0041` (Poké Center flow) each saved you multiple trial-and-error steps. **This is your single best habit — keep reading before you walk.**
- **Empirical one-press probes.** 6155 (UP into the ↓ ledge) cost one step and produced a verified fact. Cheap probes are good; **bundle them** with a `run_code` or memory write.
- **Two-press door pattern.** 6169 (Poké Center) and 6181 (Gym) both landed cleanly. Never vary it.
- **`run_code` BFS for route proof.** It correctly found the ledge route through the Route 4 east pocket. It is what makes the manual batches at 6162–6167 work. Keep it.
- **Verified-and-stored discoveries.** `route4_east_cerulean` at 6168 is exactly the right instinct: a new map connection, proven by action, written to memory immediately.
- **Bundling.** 6168 (complete_direct_objective + replan + memory + nav) and 6158 (skill register + press) are your highest-leverage habit.
- **`nav_v2` on sprite-free maps.** 65, 19, and 13 presses, all `arrived`, zero stalls. The tool is fine.

---

## IMMEDIATE NEXT STEPS (you are at 6200 — CeruleanGym (5,7), context `battle`, Charmeleon Lv28 at 65/77, just beat a SWIMMER — **not Misty**)

1. **This step: confirm the fight is actually over.** `run_code` → print `get_game_state()` context and the current dialog line. If context is still `battle`/`dialogue`, batch `["A","A","A","A"]` in the same step. **Do not attempt movement.**
2. **Then: bundle two writes before you move again.**
   - `process_skill(action="update", id="battle_handler")` — persist the 6090/6183 inline config with `max_turns: 20`, the batch-pressing directive (Fix 1 Rule 3), and the observable `return_condition`. You have now hand-fought or mis-delegated **three** battles across two windows; this is the last time.
   - `process_skill(action="update", id="nav_v2")` — the object-awareness + press-cap patch (Fix 2). You are one gym door away from spending another 80 presses.
3. **Then recompute the path to Misty at (4,2).** From (5,7): re-read `get_map_data()` **post-battle** (the defeated trainer's `N` is gone), run a `run_code` BFS with **objects merged into the blocked set**, and print the route. Execute it as an explicit button batch — do **not** re-issue `nav_v2` blindly.
4. **Facing Misty → launch the persisted `battle_handler`**, not hand-typed presses. She is Water-type; check your party's HP and move types before committing. If Charmeleon is <50% HP, the Poké Center door is one nav away and healing is free — take it.
5. **Cascade Badge → `complete_direct_objective` + memory write in one bundled step**, then replan the next arc (Cerulean → Route 24/25 → Rock Tunnel, per the guide section you already read).

## STILL OUTSTANDING
- **`battle_handler` in the registry, with `max_turns: 20` and the batch directive.** Three windows of battle losses; this is the fix.
- **`nav_v2` object-awareness + `path_length+6` press cap.** Your largest single-step cost, unpatched for a second window.
- **`replan_objectives`** — create the next arc objectives properly (real array, verify `edits_applied`) once the badge is secured.
- **Bag check.** You have not verified inventory in many steps. Confirm Potions and Escape Ropes before the gym rematch — Misty's full team is still ahead of you.
