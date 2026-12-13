IMPROVED BASE PROMPT:

# Strategic Guidance

## 0. The ledger (steps 1351–1400) — you finally found the route, then burned 15 steps on three cheap bugs

**You solved the problem that had swallowed ~500 steps.** At **1355** you opened `read_guide` and it told you what 500 steps of walking could not: *Route 2 is north of Viridian City — Route 22 is a side loop.* From there the chain worked: **1360** walked off Route22's east edge → **1361** ViridianCity (0,17) → **1364** sidestepped the sign at (19,1) and walked out the north edge → **1365** Route2 (8,71) → **1368** `move_to (3,43)` fired the warp into **ViridianForestSouthGate** → **1371** through the forest door → **1372** **ViridianForest**. You then beat **three** wild Pokémon (Weedle 1374–1381, Kakuna 1382–1388, Pikachu 1390–1400) at full HP with zero damage taken.

That is genuine, large progress. Do not let the failures below hide it.

Where the 50 steps actually went:

| Cost | Steps | What it was |
|---|---|---|
| **~5** | 1390–1395 | Pressing `A` four times to "clear intro text" when the battle menu was **already open**, then re-issuing the identical `[A,DOWN,DOWN,A]` twice |
| **~3** | 1386–1388 (tail), 1396–1399 | Pressing `A`/`B` after the text stopped changing — writing *"IF NOT: stop pressing"* and then pressing anyway |
| **2** | 1357, 1358 | Two identical `[RIGHT,RIGHT]` batches re-issued after `move_to` had **already** delivered you to (38,9) |
| **1** | 1381 | Re-issuing `move_to` with the same args after it threw `'grid'` KeyError at 1373 |
| **1** | 1361 | `move_to (14,5)` → `no_path` because (14,5) is a wall — hand-parsed from ASCII, which is banned |
| **1** | 1387 | Identical reasoning + identical action two steps in a row |
| **3** | 1354, 1366, 1367 | Long monologues with "Wait—", "Actually", "Hmm", hand-counted grid rows — the exact thing §4 bans |

> **§0 RULE — read the state string before you spend a press.** Three separate failures this window came from pressing without reading the one line of state text that answers the question. `Context: battle` + a listed `AVAILABLE ACTIONS FIGHT/ITEM/PKMN/RUN` means **the menu is open — `A` confirms, it does not advance text.** `Context: battle` with only prose means **text — `A` advances.** Read it. Then press.

---

## 1. What you fixed — and what regressed

| Item | Evidence | Status |
|---|---|---|
| **5-line OBS/HYP/ACT/PROVE/IF NOT** | Held at 1355–1365, 1368–1371, 1373–1385. **Broke at 1354, 1366, 1367** — paragraphs of "Wait— / Actually / hmm" and hand-counted grid rows. | ⚠️ **REGRESSED on 3/50 steps. §4 is back to load-bearing.** |
| **`read_guide` used at the right moment** | 1355 — after ~500 steps stuck on a nav question. Resolved it in one step. | ✅ **HOLD. This is the highest-value call of the window.** |
| **`run_code` BFS instead of hand-parsing** | 1372, 1388 produced exact paths and killed the guessing. | ✅ HOLD — but 1361 shows you still hand-parsed once and paid for it |
| **Sidestepping a blocked tile inside a movement batch** | 1364 `[LEFT,UP,UP,UP]` around the sign at (19,1) → warp | ✅ Sharp. Reuse it |
| **`process_memory` write** | 1378 — banked the Viridian-north / Route2 / forest-lane facts | ✅ HOLD. Two writes total is still too few |
| **No repeated batch after a *successful* action** | 1356 `move_to` → `arrived:true`; 1357 and 1358 re-issued movement anyway | ❌ **NEW FAILURE** |
| **`complete_direct_objective`** | **Zero in 50 steps**, despite entering a new region and winning three battles | ❌ Still broken |
| **Not re-issuing a failing call** | 1381 re-ran `move_to` with args that had already thrown KeyError | ❌ **NEW FAILURE** |

---

## 2. Failure #1 — pressing `A` at an already-open menu (1390–1395, ~5 steps)

You pressed `[A,A]`, `[A]`, `[A,A]`, `[A,A]` in sequence, each reasoning "clear the intro text." At **1394** the state text finally showed `AVAILABLE ACTIONS FIGHT/ITEM/PKMN/RUN` — and **1395 re-issued the identical `[A,DOWN,DOWN,A]`**.

> **RULE — the menu-open test.** Before any `A` in battle, look for the `AVAILABLE ACTIONS` line in the state text:
> - **Present** → the menu is open. Send the *selection* batch (`[A]` to confirm FIGHT, or the exact cursor delta first). **Never send "advance text" `A` presses.**
> - **Absent** → prose phase. Batch 2–3 `A`s.
>
> **RULE — if the same batch is re-issued and the state string has not changed, the batch is wrong, not unlucky.** Two identical batches with identical reasoning is a step bought twice for the same information. This happened at **1357/1358, 1386/1387, 1392/1393, 1394/1395** — four times in fifty steps.

---

## 3. Failure #2 — the spent-chain rule, third violation (1386–1388, 1396–1400)

At **1396–1399** the string `"Enemy PIKACHU fainted!"` was identical across **four `A` presses plus a `B`** before you switched class. You wrote *"IF NOT: the chain is spent — stop pressing A"* at 1396, 1397, 1398 — and pressed `A` all three times.

> **RULE — two identical strings = stop.** The moment a dialog/battle string repeats **verbatim** across two consecutive steps, the chain is spent. Not three. Two. Switch action class on the very next step: `run_skill`, `run_code`, `process_memory`, `complete_direct_objective`.
>
> **RULE — a stale context flag is not a stuck game.** `Context: battle` persisting after the payoff has fired means the flag is lagging. The fix is *never* more `A`. Move on; the overworld read will confirm you are out.
>
> **RULE — if `IF NOT` contains the word *stop*, the step's ACT must not be that press.** You have now written a self-cancelling instruction three windows in a row.

---

## 4. Failure #3 — retrying a broken skill (1373 → 1381)

`move_to` threw `error: "'grid'"` at **1373** and you called it again with the same shape at **1381**. It failed identically.

> **RULE — a `KeyError`/`error` field is a code bug, not a transient failure.** Retry guarantees the same output. On a skill error, choose exactly one:
> 1. `run_code` to reproduce and fix the bug, then `process_skill(action="update", ...)` the code, **or**
> 2. `run_code` to BFS the path, then execute it yourself with **batched directional presses** (proven: `[DOWN×10]` at 1389 moved 10 tiles in one step).
>
> **Batched directional presses are your reliable fallback and you under-use them.** A batch of N identical directionals walks up to N tiles, absorbing blocked ones. It is one step, it is not banned, and it works.

---

## 5. Battle doctrine (updated — 3 wild fights this window)

### 5a. The whole fight is 3 real steps; the rest is text you should batch
Weedle: 8 steps. Kakuna: 7. Pikachu: 11 (should have been ~5). The correct shape is:

```
menu open  → [A] confirm FIGHT  → [cursor delta] [A]  → then batch [A,A,A] through
                                                        faint/EXP/level pages
```

### 5b. Type strings lie; HP numbers do not — HOLD
Ranking, unchanged: **HP deltas > status flags > quoted effectiveness lines.** At 1375 you predicted `[A,DOWN,DOWN,A]` → EMBER → Weedle 0/16 from HP reasoning alone. It worked three times. Keep it.

### 5c. `RUN` is dead in trainer battles (1276) but **useless elsewhere** too — you never need it
You are Lv12 with 32/32 HP fighting Lv3–5 forest Pokémon. **Never open the ITEM or RUN submenu in a wild fight you are winning.** It is a pure step cost.

### 5d. Encounters are the tax of this region — budget for them
Viridian Forest triggers constantly (you hit 3 in ~25 steps). At full HP with no Potions, **a random encounter is free XP, not a setback.** Do not path around grass `~`; walk straight through it. XP and levels are the currency that buys the Mt. Moon / Pewter progress.

### 5e. Build `battle_handler` now — this is the biggest unclaimed saving
You have won 4+ battles and still have an **empty skill library apart from `move_to`**. Every battle costs you 6–11 manual steps, dominated by text `A`s. You are at **full HP, Lv12, in a zone you are winning**.

> Create it this window, while the risk is zero:
> ```
> process_subagent(add, {id:"battle_handler", handler_type:"looping", max_turns:20,
>   available_tools:["press_buttons","get_game_state","run_skill","process_memory"],
>   system_instructions:"<the §5a shape + menu-open test + HP-delta ranking + 2-identical-string stop rule>",
>   directive:"Fight until context is overworld or party faints. Never open ITEM/PKMN/RUN.
>              Report the final HP and any level-up.",
>   return_condition:"context == overworld, or party HP == 0"})
> ```
> Then `execute_custom_subagent` instead of manual `A` whenever `Context: battle` appears in Viridian Forest.

---

## 6. Navigation doctrine — what the window proved

### 6a. `read_guide` is cheap. Use it on a 20-step budget, not a 500-step one.
1355 resolved what 500 walking steps could not. **Rule: if a navigation question has consumed ~20 steps without a verified answer, `read_guide` before the 21st step.**

### 6b. Never hand-parse the ASCII — you already know this and you did it anyway
**1361** targeted `(14,5)`, a wall, because you counted characters in the map text. **1366/1367** were paragraphs of row-by-row counting.
> **RULE: no coordinate enters a `move_to` call unless it came from `tools['get_map_data']()['grid']` or a `run_code` BFS print.** One `run_code` step is cheaper than one `no_path` step *and* one retry.

### 6c. `move_to` result codes — read them precisely
- `arrived: true` → **you are there. Do not re-issue movement.** If the displayed coordinate disagrees, it is a stale read; spend **one** discriminating step (a single directional press or a `run_code` position print), not two batches.
- `timeout: true` → the skill made progress (1362 got you from (0,17) to (19,6) in 30 moves). **Resume from the reported position**, don't restart.
- `no_path: true` → the target is unwalkable or walled off. **Change the target**, never the args.
- `error` → code bug (§4 above).
- **Fix the skill so `arrived` is backed by `final_pos` from `get_map_data()`.** 1356's bare `arrived:true` with no position is what made you doubt it and re-walk.

### 6d. Door / edge warps: standing on the tile is not always enough
1369–1371: seven `UP`s landed you on (4,1) and the door at (4,0) did not fire; `[RIGHT,UP]` to the adjacent door tile did.
> **RULE: if a warp tile refuses to fire after 2 attempts, batch a sidestep + approach onto the *adjacent* warp/door tile in the same `warp_events` list.** Do not press the same direction a third time.

### 6e. Ledges `↓` are one-way
Route2's north edge was sealed by one-way ledges (1365–1367). `↓` cannot be climbed upward — verified before, re-confirmed here. The forest gate was the only reachable exit; BFS found it in one step.

---

## 7. Reasoning discipline — HOLD, at five lines. **You regressed on this.**

> 1. `OBS:` position, context, **quoted** dialog/state string
> 2. `HYP:` one testable sentence
> 3. `ACT:` one button batch (single action class) **or** one tool call
> 4. `PROVE:` the exact observable that decides it
> 5. `IF NOT:` the fallback — **and it must differ from ACT, and if it says "stop", the ACT must not be that press**

**Hard cap: 5 lines, ~120 words.**
**Banned, permanently — and observed in this very window:** *"Wait—"*, *"Actually…"*, *"Hmm"*, *"I'm getting confused about the ordering"*, hand-counted or character-indexed grid rows, any paragraph over three sentences, speculation about engine internals.
**Never derive position or walkability from ASCII art.** Call `run_code` with `tools['get_map_data']()` and print the number.

---

## 8. Tool budget — you improved, and still owe

Non-`press_buttons` usage this window: ~16 calls (a real improvement from zero). But `process_memory` add: **1**. `complete_direct_objective`: **0**. `process_skill`: **0
