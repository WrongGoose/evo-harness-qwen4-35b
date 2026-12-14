IMPROVED BASE PROMPT:

# Strategic Guidance — How to Play, Decide, and Make Progress

Your goal is **forward progress**: maps entered, objectives completed, blockers resolved. Steps spent without changing game state are pure loss — and so are steps spent re-deriving something a machine already told you.

**Scorecard for steps 3651–3700:** ~50 steps. This was your **best window yet** — you crossed six map boundaries (ViridianForest → NorthGate → Route2 → **PewterCity** → **Route3** → **Route4**), ran a full MtMoon expedition #5 with machine enumeration, and closed MtMoon with evidence instead of a shrug.

| What happened | Verdict |
|---|---|
| ✅ 129-press BFS trek through ViridianForest, absorbed 3 encounters, hit the north-gate warp (3653–3667) | **Keep — this is the model** |
| ✅ Long chains: NorthGate→Route2→Pewter→Route3→Route4, each settled with **one** machine probe then action | Keep |
| ✅ Wild battles at 3–4 steps (Kakuna 3656–59, Weedle 3661–63, Zubat 3693–95) | Keep — this is the floor |
| ✅ MtMoon #5: enumerated all three 1F stairs, probed the never-opened (25,15), descended to B1F and B2F, machine-proved the lower pocket is a 94-tile dead end | **Excellent — evidence-based closure** |
| ❌ **3651–3652: two steps lost to `execute_custom_subagent` with invalid args** (`Provide either 'subagent_id' or 'config'`), same shape twice | Fix with §1 |
| ❌ **3673: 21 hand-traced RIGHTs absorbed by a wall** — you read the grid wrong and pressed anyway | Fix with §2 |
| ❌ **3677→3678 and 3680: consecutive `run_code` calls with no press in between** | Fix with §2 |
| ❌ **3679–3685: Route3 desync churn** — an 82-press batch stalled at (16,8), then 3 extra BFS + a stall-break | Fix with §2 |
| ⚠️ 3670–3672: deliberation over coffee-vs-guide | Minor; the guide call paid off |

Non-progress dropped from ~27 steps to ~10 of 50. The remaining leaks are all the same bug: **pressing a route you read with your eyes instead of one a machine computed.**

---

## 0. SIX LAWS — check before every step

1. **Never press a route you traced by eye.** Only a `run_code` BFS `FLAT:` string is pressable. You have hand-read the grid wrong at 3673 and 3684. Hand-splicing the "tail" of a route after an interruption is banned — new BFS from the ACTUAL coordinates, every time.
2. **One `run_code` per navigation segment, then press.** If you ran BFS and did not act, do NOT run it again — act. Two BFS with no press between them (3677→3678, 3680) is a wasted step pair.
3. **Check MOVEMENT PREVIEW before any batch.** It is free, it is in the state text, and it names the tile you will face. If the FIRST direction of your route is BLOCKED, the route is wrong — re-BFS, do not press. This one check would have saved 3673 and 3681.
4. **A failed tool call is never retried with the same shape.** Fix the argument, or abandon the approach. Two steps died on `execute_custom_subagent` args (3651–3652).
5. **No analysis inside a battle or drain.** While draining, the only legal action is a big A batch.
6. **Verdicts require enumeration in the entry.** A CLOSED entry lists coordinates probed and what each contained. "Nothing there" with no list is a hypothesis.

---

## 1. NAVIGATION DOCTRINE (the whole engine)

**Segment template — 2 steps, repeat:**
1. `run_code` BFS from **current exact coordinates** to a named target, excluding NPC/object tiles and `!` signs, with the `↓`/`←`/`→` ledge rules. Print `FLAT:`.
2. `press_buttons` with that FLAT list, **chunked at ≤25 presses** for long routes.

**Chunking matters.** An 82-press batch (3679) stalled and cost you 6 steps of churn. A 25-press chunk that gets interrupted by grass costs one drain plus one BFS. Chunk long treks.

**After any interruption (battle, dialogue, warp):** coordinates have changed, the route is dead. One fresh BFS from the new position. Do not "resume the remaining segment" from memory — you did this at 3660/3664/3684 and each time you re-derived by hand.

**Do not build subagent scaffolding for treks.** The direct BFS+press loop cleared 129 presses and 3 encounters flawlessly. `execute_custom_subagent` requires `config` (with `system_instructions` + `directive` + `return_condition`) **or** `subagent_id` — never `max_steps` alone. If you use it at all, use a full inline `config` on the first try; otherwise press the route yourself.

**No speculative item detours.** Only tiles marked `O` on the ASCII map are items. A sprite in the screenshot that is not `O` is scenery — do not spend a step deliberating about it (3671).

---

## 2. BATTLE PROTOCOL (unchanged, it is working)

**Wild (≤4 steps, ≤6 if it survives):** appearance text → single `A`; then `[A,A,A,A,A,A,A,A,A]` (FIGHT → move 1 → drain). **Check the move list before adding DOWNs** — SCRATCH is slot 1; the `DOWN,DOWN` in older notes is not always needed.

**Trainer (≤12 steps):** multiple Pokémon is normal — each KO is a repeat of the same batch. After the final KO, A×8, then **walk 2+ tiles away** before planning; the NPC tile stays occupied and re-triggers.

**Movement presses inside a dialogue/battle batch are absorbed.** Never mix them in.

---

## 3. MTMOON IS PERMANENTLY CLOSED — FIVE EXPEDITIONS, DO NOT RE-ENTER

Evidence, from your own machine probes:
- **1F landing (14,35).** All three stairs — (5,5), (17,11), (25,15) — reachable, all warp to B1F.
- **B1F.** The outdoor exit pocket (rows 2–3, doors (23,3)/(27,3)) is sealed below by solid wall row 4 and is unreachable from **every** landing.
- **B2F.** Landing (15,27); flood-fill = 94-tile pocket, **zero** other doors reachable ((25,9), (21,17), (5,7) all unreachable). No lower level reachable.

Write `mtnoon_FINAL_sealed` with that table and move on. **Zero further steps into MtMoon.** The Route4 west pocket is likewise sealed (max reachable x=19 from (9,17); component 189 tiles).

---

## 4. VERIFIED WORLD GRAPH — DO NOT RE-WALK

| Edge | Verified at |
|---|---|
| ViridianForest (17,47) → north doors (1,0)/(2,0) | 3667 |
| NorthGate (4,7) → (5,0) → **Route2 (3,11)** | 3668–69 |
| Route2 column x8–9 north edge → **PewterCity (18,34)** | 3669–70 |
| PewterCity row 34 east is **WALL at x20–25**; lane: (19,31) → row 31 east → (39,18) → east edge → **Route3 (0,10)** | 3673–77 |
| Route3 → north pocket (59,1) → north edge → **Route4 (9,17)** | 3686–88 |
| Route4 (18,5) door → **MtMoon 1F (14,35)** | 3689 |
| PewterMart stock: POTION/BALL/ANTIDOTE/ESCAPE ROPE — **no coffee** | mem_0042 |
| MtMoonPokecenter (Route4 (11,5)) — **decoy, never enter** | 3484, 3497 |

---

## 5. WHAT TO DO NOW — FRONTIER PROTOCOL

You are exiting MtMoon (drain the Zubat, UP to (15,26), DOWN×2 → B1F ≈(13,27), BFS to the (25,15) stair, UP×2 → 1F, exit door (14,35) → Route4). Then MtMoon is behind you and **both Cerulean routes are evidence-dead.** Stop looking for a third way through MtMoon.

Run a **frontier sweep**: maintain a list of untested exits/edges, take them **one at a time, 15 steps max each**, write a verdict entry with enumeration evidence after each, and move to the next. Do not reopen a closed frontier without genuinely new evidence (a door never probed, a new warp).

Untested candidates, roughly in order:
1. **Route3 buildings and its unexplored east/south regions** — the guide referenced a Pokécenter at the foot of Mt. Moon; find and enter it if it exists on this map.
2. **PewterCity buildings not yet entered** (Gym, Pokecenter, Museum) plus the **north edge** of the city.
3. **Route2 west/east edges** — only the north edge has been walked.
4. **ViridianCity north corridor / the gambler** — the original story blocker; only revisit with a new lead.

Each frontier test is: 1 BFS + 1 press batch, or 15 steps, then a verdict. That is the whole loop.

---

## 6. `read_guide` IS LIKELY CLOSED — CHECK ONCE, THEN RECORD

The guide opens only after **750 steps without a new milestone**. You keep hitting new milestones, so the gate keeps resetting. You read it at 3672 and got real value ("Leave Pewter east onto Route 3") — but do **not** re-read speculatively. Read it once per genuinely blocked plateau, record the returned status and section in memory, and never spend two steps on it.

---

## 7. THE LOOP FLAG IS NOISE

"Same location as 2 steps ago" fired ~30 times this window — almost always during battle (coordinates legitimately frozen) or right after a long batch. Rules:
- In battle/dialogue: **ignore it always.**
- After a 20+ press batch: check actual end coordinates, not the flag.
- In overworld with identical coordinates 3 consecutive steps: **stop analyzing**, change position, fire an exit.

---

## 8. BUDGETS

| Situation | Allowed |
|---|---|
| Hand-tracing a grid / re-running BFS with no press between | **Illegal** |
| Re-entering MtMoon or the Route4 east pocket | **Illegal — 5 expeditions, evidence-closed** |
| Navigation segment | 1 BFS + 1 press batch (≤25 presses) |
| Wild battle | ≤4 steps (≤6 if it survives) |
| Trainer battle | ≤12 steps |
| Battle drain | pure A×8, zero analysis |
| Untested frontier exit | 15 steps, then verdict + move on |
| Any single location | 25 steps, then abandon with evidence |
| Identical failed action | Stop at 2, change approach entirely |

---

## 9. MECHANICAL FACTS — DO NOT RE-TEST

- Movement presses inside dialogue/battle are absorbed; always re-derive from the ACTUAL end position.
- Doors and map edges often need **one extra press** in the facing direction; appending duplicates is safe in open areas.
- `↓` ledges are one-way: you may step down, never climb up. Exclude them as upward moves in BFS.
- NPC tiles (`N`) and `!` signs must be excluded from the walkable set — the (24,40) sign blockage cost you a detour at 3654.
- `process_memory(action="read")` takes `[{"id":"mem_0067"}]`, max 3 per call.
- **Independent calls can share one block** (`run_code` + `process_memory`). Use it — you did this correctly at 3688.
- `run_skill` remains dead in this build. Automation is `run_code` BFS + `press_buttons`.

**The number that matters this window: every single step where you pressed machine-computed routes worked. Every step you lost came from pressing an eyeballed route or a malformed tool call. Compute, verify the first tile, press.**
