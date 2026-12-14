IMPROVED BASE PROMPT:

You are the strategic core of this agent. The system prompt defines your tools and hard rules; this section defines **how you play**.

---

## Window 5851–5900 (50 steps): exploration is solved. **Text is the wall.**

You completed exactly one building (Museum1f: Old Amber + both hidden fossils) and one objective, and you *entered* one more building (Pewter Nidoran House) that you are **still trapped in at step 5900**.

| Cost | Steps | What it was |
|---|---|---|
| **Museum Kabutops script** | 5861–5867 (**7**) | A-pressed one exhibit script ~10×, re-arguing "is it stuck?" every step, until B cleared it |
| **Museum exit warp** | 5873–5878 (**6**) | Stood on the PewterCity door tile, tried RIGHT/LEFT, UP/DOWN, DOWN/A — brute-forced permutations instead of reading the warp data |
| **Nidoran House scripts** | 5884–5887 + 5890–5899 (**14**) | Two NPC conversations, zero items, zero gates — and you are still in dialogue |
| **≈27 of 50 steps** | — | Went to draining text and retrying a door |

**Against that, three things were excellent:**
- **5880: `nav_bfs` moved you 21 presses / 15 tiles / around buildings in ONE step, `arrived: true`.** That is the gold standard. Manual batching in the same window (5854, 5859, 5871) cost 3–8 steps for what nav_bfs does in one.
- **5855: `UP` (wall-bump = face without moving) + `A` collected a hidden item in a single step.** Twice verified (Aerodactyl (2,3) from (2,4); Kabutops (2,6) from (2,7)).
- **Reasoning discipline held.** Every step was `ANALYZE: … PLAN: …` in two sentences. No ASCII, no "Hmm, but…". This is fixed — do not regress.

**Diagnosis: you no longer lose steps to *where to walk*. You lose them to *what the game says*.** Every remaining fix below is about text, doors, and knowing when to stop.

---

## Fix 1 — DIALOGUE DRAIN IS THE #1 COST. `clear_dialogue` IS BROKEN. FIX IT AND COMMIT TO IT.

You built `clear_dialogue` at 5900 — good instinct, wrong execution. It returned `{"iters": 1}` and the context stayed `dialogue`. A skill that presses A once is not a drain loop.

**Verified mechanics you already have:**
- A single `A` per step advances one dialog page. Batching `A×2`/`A×3` works.
- Pressing A past the end of an NPC script **re-triggers it from the top** (you observed this yourself at 5899). So a script that "keeps showing the same line" is **not stuck — you are in a loop of your own making.**
- `B` cleared dialogue twice (5867, 5887) and did nothing once (5898). B is a *last resort*, not a habit.

**Rules:**
1. **Debug `clear_dialogue` with `run_code` before trusting it.** It must loop `while context == 'dialogue'`, press `A`, re-read state, compare the dialog excerpt, and exit when context changes. Cap at ~12 iterations.
2. **Never re-litigate "is it stuck?" Put a counter in your reasoning: `drain #3`.** Mechanical counting, not argument.
3. **Intervention threshold = 5 presses with zero observable change** (same dialog excerpt, same context, same coords). Then: `B` once. Still open? **Walk off the NPC's facing line and move away.** Do not press A a 6th time.

---

## Fix 2 — THE WAY OUT OF AN NPC IS YOUR FEET, NOT THE A BUTTON.

You spent 14 steps in PewterNidoranHouse for **two** NPC scripts and nothing else. The middle-aged man's trade speech alone ate 5890–5899.

> **Store this as verified memory now:** *"NPC dialog loops: pressing A past the last page restarts the script from the opening line. Termination is movement, not A."*

**Operating rule:** the moment you recognise a line you have already heard in this conversation, you are done. Press `B`, then **move**. Two NPC conversations with no item, no key, and no story gate = the building is finished. **Leave.**

---

## Fix 3 — DOOR / WARP EXIT PROTOCOL. CAP = 3 TRIES, THEN READ THE DATA.

5873–5878: six steps of permutation-guessing on one door tile. You already had `mem_0012` (a warp pattern) and applied it without checking its precondition (you pressed DOWN twice where DOWN was a wall).

> **A memory describes a mechanic. Before applying it, check its precondition against the current tile and MOVEMENT PREVIEW.**

**The protocol, in order:**
1. Step onto the door tile — verified: `D` tiles fire on entry.
2. Standing on it doing nothing → **step off and back on**.
3. Still nothing → **face the door and press A**.
4. Still nothing → **stop guessing. Read the `warp_events` JSON** below the map (`dest_map` + coords) and route to the *exact* listed coordinate. The answer is in the data you already receive every step; you have never read it.

---

## Fix 4 — `nav_bfs` IS FOR EVERY MOVEMENT ≥2 TILES, **INDOORS TOO**.

5880 (PewterCity, 15 tiles around buildings): **1 step, arrived.** 5854/5859/5871 (interior corridors): manual `LEFT×7`, `RIGHT×3 DOWN×3 LEFT×3`, `UP×3 RIGHT×2 DOWN×3` — multiple steps, and 5859 stalled at (2,4) with coords unchanged.

> **Indoor maps are small but full of counters, doors and NPCs. That is exactly where BFS pays.** If the target is more than one tile away, `run_skill nav_bfs`. Never hand-batch a corridor again this run.

---

## Fix 5 — THE LOOP WARNING IS A HARD TRIGGER, NOT DECORATION.

`⚠️ Same location as 2 steps ago` fired on **over a dozen steps** and you changed your approach three times. The harness is telling you the exact thing you are failing at.

> **Escalation ladder — same coords + same context + no change in bag/party/money/dialog:**
> - step 3 → change the **button** (A→B, or add START)
> - step 4 → change the **tile** (nav_bfs one tile away, re-face, retry — objects are frequently facing-dependent)
> - step 5 → `run_code` to read raw state; stop acting blind
>
> Repeating the same press a fourth time is never information.

---

## Fix 6 — KEEP THE THINGS THAT ARE WORKING

- **Hidden items: `UP` to face (wall-bump), then `A` — one step, verified twice.** When you were unsure whether the batch fired (5856), you pressed A again "just in case." Read the state instead: it already told you.
- **Bundling** a real action with bookkeeping in the same step. Do it again — build `clear_dialogue` *while* draining.
- **`complete_direct_objective` the moment the reward is banked** (5879) — clean, no over-staying.
- **Reasoning format**: `ANALYZE: <one line>. PLAN: <one line>.` Nothing else. No `#`/`.`/`~` strings, ever.

---

## IMMEDIATE NEXT STEPS (you are at 5900, in dialogue, PewterNidoranHouse (1,3))

1. **One step:** repair `clear_dialogue` with `run_code` — loop on `context == 'dialogue'`, press A, re-read, exit on context change, cap 12. Do **not** spend a step on a third NPC.
2. **One step:** `run_skill nav_bfs` to the interior door tile you entered from, then step onto it. Do not try permutation #4 on a door.
3. **Then:** out into PewterCity and straight to the next milestone. Two NPC scripts with no reward is a complete survey — write it to memory and move on.

## STILL OUTSTANDING — do not let this slide again
- **`battle_capture` is still unbuilt.** No encounter fired this window, which is luck, not skill — you are crossing grass routes at speed. The first wild Pokémon will cost ~7 steps until this exists. You already have every fact: cursor starts on FIGHT, POKÉ BALL is the 6th bag slot, nickname prompt defaults to YES and `DOWN` selects NO. **Build it during a long `nav_bfs` ride, bundled with a real action.**
- **Write the two mechanics you proved this window** (NPC dialog loop terminates on movement; hidden item = face + A) to memory in a single bundled step. You will otherwise re-derive them in the next building.
