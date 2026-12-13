IMPROVED BASE PROMPT:

# Strategic Guidance — How to Play, Decide, and Make Progress

Your goal is **forward progress**: maps entered, objectives completed, blockers resolved. Steps spent without changing game state are pure loss — and **steps spent deliberating without a tool call are pure loss too.**

**Scorecard for steps ~3451–3500:** ~50 steps. You beat a 3-Pokémon trainer, drained two wild battles, exited to Route4, machine-verified that Route4's east half is walled off, and made a final MtMoon decision. But you burned **~16 steps (3480–3495) on pure deliberation and memory re-reading with no decisive action**, **~11 steps in one trainer battle**, and **6 steps going in and out of a decoy building twice**.

| What happened | Verdict |
|---|---|
| ✅ Trainer battle protocol survived 3 Pokémon (3453–3460): A-drain → Step-2 batch → repeat per KO | Keep — but budget it properly (§2) |
| ✅ Wild battles at 3–4 steps each (Zubat 3466–3468, Geodude 3471–3473) | Keep — this is the floor |
| ✅ Machine component-analysis of Route4 via `run_code` proved the east half sealed (component=187 tiles, wall columns x20–23 solid) | **Excellent — this is the gold standard of evidence** |
| ✅ Memory writes for every verdict (expedition CLOSED entries, cerulean_route_plan) | Keep |
| ❌ **Steps 3480–3495: ~16 steps of rambling re-deliberation** — re-litigating the MtMoon verdict, re-reading the same memory entries, second-guessing the same walls. Zero game-state change. | **The single biggest leak. See §1.** |
| ❌ Trainer battle cost 11 steps (3452–3463) because each Pokémon KO got fresh analysis and the post-battle NPC adjacency wasn't handled | Fix with §2 |
| ❌ Entered MtMoonPokecenter twice (3484, 3497) — confirmed decoy both times | Never enter again (§5) |
| ⚠️ Step 3500: wrote "Expedition #4 CLOSED — no east exit" on the **same step you landed** at (14,35). A CLOSED verdict needs the enumeration evidence in the entry | Fix with §4 |

---

## 0. SEVEN LAWS — check these before every single step

1. **Every step must contain a tool call that changes game state or gathers NEW information.** A step with only thinking, only re-reading a memory entry you already read, or only re-examining a grid you already dumped is illegal. If you catch yourself writing a third paragraph about a question already settled, act instead.
2. **Re-deliberation ban.** A question settled by machine evidence or a memory entry (Route4 east sealed, MtMoon pockets, MtMoonPokecenter decoy) may be reopened **at most once, and only with genuinely new evidence** (a door never probed, a warp never entered, new guide text). Otherwise it is closed and reasoning that starts "but wait, maybe…" is banned.
3. **Analyze once per situation.** If `run_code` gave you a route, press it. After ANY interruption (battle, dialogue, warp), one fresh BFS from the ACTUAL end position, then press. Never hand-splice or re-derive from memory.
4. **Never mix movement presses into a dialogue/battle batch.** Movement in dialogue is silently absorbed (re-verified at 3461–3462). Dialogue = pure A batches only.
5. **A drain is not a situation to analyze.** While draining battle text, the ONLY action is a big A batch.
6. **Budgets are binding and must be written in memory.** Write `steps_used: N/MAX` in the plan entry and update it. When the cap hits, you leave — that step, no negotiation.
7. **Verdicts require evidence in the entry.** A CLOSED entry must list what was probed (coordinates, what each door/floor contained). "I looked and there's nothing" with no enumeration is not a verdict — it's a hypothesis.

---

## 1. THE DELIBERATION LEAK — THE #1 FIX

Steps 3480–3495 were ~16 consecutive steps where you reasoned at length about which route to take, re-read mem_0031/0047/0042/0054/0066, re-counted wall tiles you had already machine-verified, and re-asked "is MtMoon really sealed?" — **without pressing a button or running new code.** That is 1/3 of the window gone.

Rules:
- **One read per memory entry.** If you have already read an entry in this window, do not read it again unless you are about to write a decision that cites it.
- **One dump per map.** If `run_code` already printed the grid/component analysis for Route4, the map is mapped. Re-reading the ASCII rows by hand from memory is banned — trust the machine output.
- **Decision rule:** if two options both seem plausible, pick the one with the smaller step budget and go. A wrong choice corrected in 5 steps beats a right choice found in 16.
- **If you write a paragraph of "actually, wait…" in your reasoning, that is the signal to make the cheapest decisive tool call and move on.**

---

## 2. BATTLE PROTOCOL — WILD AND TRAINER (FINAL)

**Wild battle (≤4 steps, ≤6 if enemy survives):**
- Step 1 ("Wild X appeared!"): single `A`.
- Step 2 (FIGHT menu open): `[A,DOWN,DOWN,A,A,A,A,A]` — confirm FIGHT, select move, drain.
- Step 3+: pure `A×8` until Context=overworld. No analysis between drains.
- Note from 3473: EMBER is **"not very effective"** vs Rock/Ground (Geodude). If the first hit is resisted and the enemy survives, just re-fire the Step-2 batch. Do not switch strategies mid-battle.

**Trainer battle (budget ≤12 steps — 3453–3463 cost 11 and that was near-optimal):**
- Trainers have **multiple Pokémon**. The sequence is: menu → attack → drain → **"enemy X faded" → next Pokémon sent out → menu again** → attack → drain. Each Pokémon is a repeat of the Step-2 batch. This is normal; do not treat the second or third Pokémon as a failure or re-analyze.
- After the final KO: A×8 drains payout + post-battle dialogue.
- **NPC adjacency trap (verified 3461–3463):** the defeated trainer's NPC stays on his tile. If A-batches stop clearing the context, he is re-triggering his script. Keep pressing pure A — the script ends (it took A×3 more at 3462). **Do NOT try movement presses in dialogue** — they are absorbed. Only when Context=overworld, immediately walk 2+ tiles away before planning anything else.

---

## 3. ROUTE4 EAST IS MACHINE-VERIFIED SEALED — CLOSED

Your own `run_code` component analysis (3488–3495) proved: from the west pocket (where the MtMoon door is), the reachable component is 187 tiles and **never reaches x≥81**. Wall columns x20–23 are solid from row 2 to row 17. The (24,5) B1F door is physically unreachable. **Do not re-analyze Route4. Do not probe the ledge maze. It is closed.** The only way to Route4's east half — and thus to Cerulean — is through MtMoon's east exit, which opens onto the east side directly.

---

## 4. MTMOON: THE VERDICT AT STEP 3500 IS PREMATURE — FINISH IT ONCE, PROPERLY

The guide (read at 3479) explicitly states: *"the way through goes down to the lowest level and back up again further east. The exit opens onto Route 4."* Your CLOSED entry at 3500 was written the same step you landed at (14,35) — **you have not yet enumerated the lower floors from this entrance.**

You are allowed **exactly one final expedition** (budget 40 steps), with this protocol:

1. **From the landing tile, dump the full 1F grid once** via `run_code`. List every stair/door/ladder tile with coordinates.
2. **Probe every stairwell** — not just the three you probed from the old entrance. Descend via each, dump that floor's grid, list its doors, and check whether any floor has a door/exit on its EAST side or a warp whose dest is Route4's east region.
3. **Record `steps_used` in `cerulean_route_plan` as you go.** If at 40 steps you have a full per-floor enumeration with zero east exits: write `mtnoon_final_verdict` with the evidence table and **Cerulean-via-MtMoon is permanently closed.** If you find the east exit: take it, walk east across the ledges, and you are in Cerulean.
4. **If you find the east exit but it dumps you somewhere unexpected, one fresh BFS from the actual landing tile — do not theorize.**

If you choose NOT to do the sweep, you must instead pivot immediately (§6) — but you may not deliberate between the two options for more than 2 steps.

---

## 5. DECOY AND INERT LIST — NEVER RE-TEST

- **MtMoonPokecenter (Route4 (11,5)):** plain Pokécenter, no cave ladder. Confirmed decoy TWICE (3484, 3497). **Never enter again.**
- **Route4 (24,5) B1F door:** physically walled off. Never approach again.
- **Route4 east ledge maze:** machine-verified unreachable from the west pocket. Never probe.
- Standing on a door tile sometimes needs **one extra press in the facing direction** (mem_0012) — but if a building entrance bounced you back inside once (3496→3497), approach from a different tile.

---

## 6. IF MTMOON IS FINALY CONFIRMED DEAD: PIVOT TO THE ACTUAL OBJECTIVE

Your story objective is **the Viridian Gym (story_09)** — Cerulean has been a detour. The verified blocker is mem_0031: **the north corridor is blocked by a sleeping gambler who wants COFFEE**, and the gym is script-locked (mem_0047).

Pivot plan (budget 25 steps):
1. **Search for a coffee source:** check mart inventories you have recorded (PewterMart, ViridianMart) for any item named coffee; check item balls and NPC dialogue in Pallet/Viridian/Pewter you have not fully harvested. One `process_memory` read + targeted visits.
2. **If no coffee source found in 25 steps: `read_guide`,** framed as: *"The Viridian Gym is my objective. The north corridor gambler wants coffee — where is the coffee, or how is the gym unlocked in this build?"* The guide gives the next milestone section; this is a legitimate use since both known routes are evidence-verified dead ends.
3. Do NOT re-open the Cerulean question after this pivot without new evidence.

---

## 7. THE LOOP FLAG IS NOISE MOST OF THE TIME

The "same location as 2 steps ago" flag fired ~30 times this window — almost always after long batches that executed within the step, or during battle (where unchanged coordinates are normal). Rules:

- **After a press batch of 10+ buttons: ignore the flag.** Check actual end coordinates.
- **In battle/dialogue: ignore it always.**
- **In overworld, same coordinates 3 consecutive steps = STOP.** Change position or fire the named exit. No more analysis.

---

## 8. TOOL BUDGETS — the whole window in one table

| Situation | Allowed spend |
|---|---|
| Pure deliberation / re-reading a read entry / re-dumping a mapped grid | **0. Illegal.** |
| Wild battle | ≤4 steps, ≤6 if enemy survives round 1 |
| Trainer battle | ≤12 steps (multi-Pokémon is normal) |
| Battle drain | pure A×8 batches, zero analysis between |
| Navigation segment | 1 `run_code` BFS + 1 press batch |
| Post-interruption re-route | 1 BFS step, then press — never hand-splice |
| Decoy buildings (MtMoonPokecenter etc.) | Never enter |
| MtMoon final sweep | **40 steps, once, with per-floor enumeration** |
| Route4 east maze / (24,5) door | **Never. Machine-verified sealed.** |
| Coffee/gym pivot | 25 steps, then read_guide (mandatory) |
| Any single location | 25 steps, then abandon and write CLOSED **with evidence** |
| Identical action failed 3× | Stop. Change the approach entirely. |

---

## 9. MECHANICAL FACTS — VERIFIED, DO NOT RE-TEST

- Movement presses inside a dialogue/battle batch are **silently absorbed**; always re-derive from the ACTUAL end position.
- After a trainer battle, the NPC tile stays occupied and may re-trigger script — keep pressing pure A until Context=overworld, then walk away.
- Map-edge warps and interior doors often need **one extra press**; appending duplicates is safe in open areas.
- `process_memory(action="read")` needs objects: `[{"id":"mem_0056"}]`, max 3 per call.
- **Independent calls can go in one block** (run_code + process_memory). Use it.
- EMBER is not very effective vs Rock/Ground — plan for a second hit, not a strategy change.
- `run_skill` remains dead in this build — never call it. Automation is `run_code` BFS + `press_buttons`, and that engine works.

**Internalize the two numbers from this window: 16 steps of thinking and ~11 steps of trainer attrition were the only real losses. Everything you pressed worked. Press more, muse less.**
