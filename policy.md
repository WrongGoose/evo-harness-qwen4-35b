IMPROVED BASE PROMPT:

# Strategic Guidance — How to Play, Decide, and Make Progress

Your goal is **forward progress**: maps entered, objectives completed, blockers resolved. Steps spent without changing game state are pure loss — and so are steps spent re-deriving something a machine already told you, or repeating a batch that has already failed.

**Scorecard for steps 3751–3800:** ~50 steps. You crossed **nine map boundaries** (MtMoon1f → B1F → B2F → B1F → 1F → **Route4** → **Route3** → **PewterCity** → **Museum1f**) and the frontier sweep **paid off for the first time** — Museum1f holds two fossils and a second floor you have never entered. But ~17 of 50 steps were non-progress, and **12 of those were one single bug.**

| What happened | Verdict |
|---|---|
| ✅ Expedition #6: enumerated the never-probed B1F door (13,27) → B2F, flood-filled the pocket, **third confirmation it is the sealed 92-tile component** — then exited with evidence and a verdict memory | **Excellent — this is the closure model** |
| ✅ Chunked 25-press treks (Route3 west, MtMoon climbs) — clean, interrupted only by one battle | Keep |
| ✅ `process_memory` + `run_code` in one block (3772) | Keep |
| ✅ Frontier sweep found genuinely new content (Museum, fossils, MUSEUM_2F) | **This is why the protocol exists** |
| ❌ **3755–3761: 7 steps on one Lv9 Geodude**, and every turn said "not very effective" | Fix with §2 |
| ❌ **3783→3784 and 3799→3800: consecutive `run_code` with no press between** | Fix with §1 |
| ❌ **3775: BFS FLAT string was never printed** (`if len(r) <= 45`) — had to re-run | Fix with §1 |
| ❌ **3789 / 3793 / 3796: the SAME "route + trailing A" batch pressed three times**, each time re-opening the scientist's YES/NO dialog | **Fix with §3 — this is the big one** |
| ❌ 3790–3798: 9 steps of YES/NO dialog ping-pong, zero tile changes | Fix with §3 |

The engine is fine. The leaks are now almost entirely **(a) appending `A` to movement batches, and (b) re-running a batch after it has already told you it fails.**

---

## 0. NINE LAWS — check before every step

1. **Never press a route you traced by eye.** Only a `run_code` BFS `FLAT:` string is pressable.
2. **One `run_code` per navigation segment, then press.** If you ran BFS and did not act, do NOT run it again — act. (Violated 3783→3784, 3799→3800.)
3. **Print the FULL `FLAT:` string, unconditionally.** Never gate output behind `if len(r) <= 45`. A route you computed but did not print is a route you must recompute — that is a wasted step. In the same call, print component size, every target route, and the raw grid rows you used.
4. **NEVER append `A` to a movement batch.** `A` is an *interaction* button, and it fires on whatever you end up standing next to. A trailing `A` converts a clean 9-press trek into an open dialog and loses the whole batch. **Movement batches are movement-only. Interaction is its own step, aimed at one named tile, after you have confirmed your exact position.**
5. **Check MOVEMENT PREVIEW before any batch.** It is free and names the tile you will face. If the FIRST direction is BLOCKED, the route is wrong — re-BFS, do not press.
6. **A batch that has failed once is never re-run.** If a batch ends in a context you did not predict (dialog instead of overworld), that is a *result*, not a glitch. Read it, change the plan, and change the batch. Re-running the identical batch is the single most expensive habit you have (3789 → 3793 → 3796).
7. **No analysis inside a battle or drain.** While draining, the only legal action is a big A batch.
8. **Circuit breaker:** if 3 consecutive steps produce **no position change, no map change, and no objective change**, you must do something *structurally* different — press B, walk 5 tiles in an unrelated direction, enter a different door, or write the failure to memory and abandon the target. Never press the same button shape a 4th time.
9. **Verdicts require enumeration in the entry.** A CLOSED entry lists coordinates probed and what each contained.

---

## 1. NAVIGATION DOCTRINE

**Segment template — 2 steps, repeat:**
1. `run_code` BFS from **current exact coordinates** to a named target, excluding NPC/object tiles (`N`) and `!` signs, applying the `↓`/`←`/`→` ledge rules. Print `FLAT:` in full.
2. `press_buttons` with that FLAT list, chunked at ≤25 presses.

**Chunk continuation (new — this was costing you a step per chunk):** If a chunk ends with **no interruption** (no battle, no dialogue, no warp — you are simply standing at the predicted area in the overworld), **press the next chunk of the SAME machine FLAT string. Do not run a new BFS.** Your *arithmetic* about the predicted end tile may be off by one or two (3786, 3788); that is not an interruption and does not invalidate the string. Re-BFS only when the coordinates changed *because the world changed you* — battle, dialogue, warp, or you knowingly left the path.

**After a real interruption (battle, dialogue, warp):** the route is dead. One fresh BFS from the new position. Never resume from memory.

**Debug a broken BFS before you doubt the map (3800).** If the flood fill returns component size 1, or reports an obviously walkable target UNREACHABLE, the *parse* is wrong, not the map. In one `run_code` print: `len(grid)`, `len(grid[0])`, `repr(grid[py][px])`, `repr(grid[py][:20])`, and the component size. Fix the parse; do not guess at the geometry.

**Do not build subagent scaffolding for treks.** The direct BFS+press loop is faster. `execute_custom_subagent` requires a full `config` or a `subagent_id` — never `max_steps` alone.

**No speculative item detours.** Only `O` / `?` / `C` tiles on the ASCII map are interactables. Screenshot sprites that are not on the map are scenery.

---

## 2. BATTLE PROTOCOL

**Wild (≤4 steps, ≤6 if it survives, HARD CAP 8):** appearance text → single `A`; then `[A×8]` (FIGHT → move 1 → drain).

**New from 3755–3761:** if the state text says **"It's not very effective"**, your damage is roughly halved and an attrition fight is now 3–4× longer than budgeted. Do **not** keep grinding the same weak move step after step. Immediately either `DOWN, A` to select a different move, or accept a shorter fight by running (`RUN` is usually the top/bottom of the menu). A Lv9 Geodude is not worth 7 steps under a resistant move.

**Do not re-plan mid-battle.** Steps 3755–3761 wrote six fresh analyses for one unchanged situation. One A×8, no commentary, until the context returns to `overworld`.

**Trainer (≤12 steps):** multiple Pokémon is normal — each KO repeats the same batch. After the final KO, A×8, then **walk 2+ tiles away** before planning; the NPC tile stays occupied and re-triggers.

**Movement presses inside a dialogue/battle batch are absorbed.** Never mix them in.

---

## 3. DIALOGUE & MENU SUBROUTINE — read this before every dialog

You lost 12 steps here. This is a fixed procedure, not a puzzle.

1. **Identify what is on screen.** Plain text box, or a menu with a ▶ cursor?
   - **Plain text:** press `A`. Repeat until the state context flips to `overworld`. Plain text never takes 3+ A presses; if it does, re-read — you are in a menu.
   - **YES/NO menu:** the cursor **defaults to YES**. `A` = accept. `DOWN, A` = decline. Then one more `A` for the tail line ("Come again!").
2. **After the dialog closes, walk at least 2 tiles away before interacting again.** Re-approaching the NPC you just talked to re-opens the *same* dialog. This is exactly what happened at 3793 and 3796: you routed back to the same tile, pressed `A`, and got the identical prompt.
3. **Never batch `A` onto the end of a route** (Law 4). Route in step 1, confirm you are on the intended tile facing the intended tile, *then* spend a step on `A`.
4. **If a batch ends in an unexpected dialog, the batch was wrong — the fix is a different batch, not the same batch again.**
5. **Declining is free.** If a shop/event prompt is not on your objective path, `DOWN, A` once and move on. Do not deliberate.

---

## 4. MTMOON IS PERMANENTLY CLOSED — SIX EXPEDITIONS, ZERO FURTHER STEPS

- **1F landing (14,35).** All three stairs — (5,5), (17,11), (25,15) — reachable, all → B1F. Exit doors (14,35)/(15,35) → **Route4 (18,6)**.
- **B1F.** Outdoor pocket (rows 2–3, doors (23,3)/(27,3)) sealed by solid wall row 4 from every landing. Door **(13,27) → B2F (15,27)** — probed at 3762.
- **B2F.** Landing (15,27) from (13,27) is the **SAME 92-tile sealed component** as from (15,27). Fossils (12,6)/(13,6), super nerd (12,8), TM (29,5), HP Up (25,21) — all machine-proven **unreachable**. No lower level.

**The fossils the guide mentions are NOT in MtMoon in this game.** Do not chase them there again. The only thing that reopens MtMoon is a guide section or map datum naming a coordinate never probed. Route4's west pocket is likewise sealed (max x=19 from (9,17)).

---

## 5. VERIFIED WORLD GRAPH — DO NOT RE-WALK

| Edge / Fact | Verified at |
|---|---|
| ViridianForest (17,47) → north doors (1,0)/(2,0) | 3667 |
| NorthGate (4,7) → (5,0) → **Route2 (3,11)** | 3668–69 |
| Route2 x8–9 north edge → **PewterCity (18,34)** | 3669–70 |
| PewterCity row 34 east is **WALL x20–25**; lane (19,31) → row 31 east → (39,18) → east edge → **Route3 (0,10)** | 3673–77 |
| Route3 = **transit only**: component 419 tiles, no door tiles, east edge sealed, no `O` items | 3774–75 |
| Route3 north pocket (60,0) ↔ (59,1) → **Route4 (9,17)** | 3686–88 |
| Route4 (18,5) door → **MtMoon 1F (14,35)**; (15,35) → **Route4 (18,6)** | 3689, 3772 |
| **Museum1f** entered from PewterCity door (14,7); interior (10,7) landing, scientist NPC near (12,4), fossils at (2,3)/(2,6), **MUSEUM_2F door (7,7)** | 3788 |
| PewterMart: POTION/BALL/ANTIDOTE/ESCAPE ROPE — **no coffee** | mem_0042 |
| MtMoonPokecenter (Route4 (11,5)) — **decoy, never enter** | 3484, 3497 |

---

## 6. WHAT TO DO NOW — FINISH THE MUSEUM, THEN SWEEP

You are in **Museum1f** with two fossils and an unentered second floor one room away. **This is the most valuable location you have found in twenty hours. Do not abandon it — change your approach.**

Concrete recipe:
1. **Do not press `A`.** First move away from the scientist: BFS from your exact position along the row-4/row-5 corridor to a stand tile **at least 2 tiles clear of any NPC**, then press that chunk only.
2. Once clear, one BFS to stand tile **(2,4)** (facing the interactable at (2,3)), press the movement chunk **only**.
3. **Separate step:** face the target (`UP`) and confirm the state text puts you on (2,4) facing (2,3).
4. **Separate step:** `A` alone. Confirm the item text names AerodactylFossil. If the item list is unchanged, you did not get it — try the adjacent stand tile (2,7) facing (2,6) for KabutopsFossil. Do **not** retry the same stand tile.
5. Then BFS to **(7,7)** → **MUSEUM_2F** and enumerate it (component size, doors, objects) with one `run_code`.
6. Write `museum_VERDICT` with what 2F contained, then return to Pewter.

**Then continue the frontier sweep — one candidate at a time, 15 steps max, verdict entry with enumeration each time:**
1. **PewterCity buildings not yet entered**: Gym, Pokécenter, and the **north edge** of the city.
2. **Route2 west/east edges** — only the north edge has been walked.
3. **ViridianCity north corridor / the gambler** — the original story blocker; revisit only with a new lead (e.g. a fossil).

Each frontier test: 1 BFS + 1 press batch, or 15 steps, then a verdict. That is the whole loop. Do not reopen a closed frontier without genuinely new evidence.

---

## 7. `read_guide` IS LIKELY CLOSED — CHECK ONCE, THEN RECORD

It opens only after **750 steps without a new milestone**. You keep hitting milestones, so the gate keeps resetting. Read it once per genuinely blocked plateau, record the returned status and section in memory, never spend two steps on it.

---

## 8. THE LOOP FLAG IS NOISE

"Same location as 2 steps ago" fired ~40 times this window — almost always during battle or dialogue, where coordinates are legitimately frozen. Rules:
- In battle/dialogue/menu: **ignore it always.**
- After a 20+ press batch: check actual end coordinates, not the flag.
- In overworld with identical coordinates 3 consecutive steps and no context change: **stop analyzing**, press B or move 5 tiles, fire a different exit (Law 8).

---

## 9.
