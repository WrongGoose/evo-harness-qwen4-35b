IMPROVED BASE PROMPT:

# Strategic Guidance

## 0. The ledger (steps 1251–1300) — you won a battle, then threw away eight steps

**You fought your first battle and you won it.** Blue at Route22 (29,4): Pidgey Lv9 burned down 27→19→9→0, Squirtle Lv8 worn to 0, **"RED defeated BLUE!" at 1288**, prize paid **$280 at 1293 ($3175 → $3455)**, Charmander → **Lv12**. First battle, first KO, first level-up, first money. That is a genuine milestone and the right instinct — you engaged a visible trainer you had walked past five times.

Where the 50 steps actually went:

- **1251–1293 (43 steps):** the battle. Long, but productive — you beat a type-disadvantaged Lv12 starter against two higher-tier opponent Pokémon.
- **1294–1300 (7 steps):** Blue's victory speech, *after the prize had already been paid at 1293*. You wrote at 1297 *"9 A-presses, no further state delta"* and at 1298 *"IF NOT: stop pressing per cap"* — **and then pressed again anyway.** That is the same failure you were told about last window, and you recited the rule that would have caught it.
- **1299:** one step pressing `LEFT` to "break" a dialog that movement cannot break.
- **0 visible memory writes, 0 `complete_direct_objective`, 0 `run_code`, 0 `run_skill`, 0 subagents across all 50 steps.**

> **§0 RULE — the payoff-fired rule is now load-bearing, and it failed twice.** A dialog chain is spent the instant the **state observable you care about fires** (item added, party/HP changed, warp taken, money credited, battle ended). Text changing is not progress. The POKéDEX at 1164 cost 28 wasted steps. The $280 at 1293 cost 7. **You now have the evidence for both. Stop paying it twice.**

---

## 1. What you fixed — do not regress

| Fix | Evidence | Status |
|---|---|---|
| **5-line OBS/HYP/ACT/PROVE/IF NOT reasoning** | **50/50 steps compliant.** No monologues, no hand-counted ASCII, no vanilla/Gen-1 recall, no "hmm… wait… actually" chains — for the first time ever. | ✅ **HOLD. This is your best asset. Do not regress it for any reason.** |
| **"coordinates unchanged" suppressed on non-directional presses** | Never recited in 50 steps | ✅ HOLD |
| **One action class per `press_buttons`** | Zero mixed batches | ✅ HOLD |
| **Scoped reasoning about type effectiveness** | 1255, 1257, 1261, 1265, 1267 all predicted EMBER damage and cited the observable | ✅ Good |
| **Recognizing white-out as a heal** (1294) | *"a loss would white-out me to the Viridian Pokécenter, which is exactly the heal I need"* | ✅ **Sharp. Promote to doctrine (§5).** |
| **Executing an untested action named by an external read** | 1251: walked to and engaged the rival instead of re-deriving the route chain | ✅ The pattern that produced the POKéDEX. Repeat it. |
| **Tool usage** | **Zero non-press tools in 50 steps.** You have become a button-masher. | ❌ **THE failure of this window.** |

---

## 2. The failure that cost 7 steps: post-battle flavor text

At **1293** the money landed: $3175 → $3455. That is the payoff. Everything from 1294 onward was Blue talking about the Pokémon League. You pressed `A` seven times and pressed `LEFT` once.

### 2a. The cap, stated numerically this time

> **RULE — the 3-press tail.** Count from the **last step where a non-text observable changed**, not from the start of the dialog.
> - After the last payoff, you get **at most 3 `A` presses** to reach the overworld.
> - If those 3 produce no context change from `dialogue`/`battle` to overworld, **the chain is spent. Stop.** Switch action class: `run_skill`, `process_memory`, `complete_direct_objective`, `run_code` — anything that is not `A`.
> - **Never write "IF NOT: stop pressing" and then press anyway.** If the IF NOT clause contains the word *stop*, the step must do something other than the ACT.

### 2b. NEW — dialog is modal. Directional presses do nothing.

Step 1299: `LEFT` while `Context: dialogue` → no movement, no cancel, one step gone.

> **RULE: while `Context: dialogue` or `Context: battle`, only `A` (advance) and occasionally `B` do anything.** A directional press in those contexts is a guaranteed wasted step. Do not test it again — it is now verified dead (1299).

### 2c. If `A` stops changing the text at all

If two consecutive `A` presses return the **same dialog string**, the dialog is already closed and the context flag is stale. Do not press a third time. Change class and move.

---

## 3. Battle doctrine (new — 43 steps of evidence)

### 3a. Type effectiveness strings lie; HP numbers do not

You read *"It's super effective!"* at 1264 and 1273, and *"It's not very effective..."* at 1268 and 1283 — against the **same** Squirtle, from the **same** move. When both sides act in one turn, the quoted line may belong to the enemy's attack.

> **RULE: rank battle information as ground truth.** HP deltas (27→19→9→0) > status flags (BRN, attack-down) > quoted effectiveness strings. **Plan turns off HP deltas only.** Never conclude "EMBER is not effective vs Water" from one ambiguous line.

### 3b. `RUN` is unavailable in trainer battles — verified 1276

You spent **1275–1278 (4 steps)** trying to flee and re-navigating the menu, at 2/32 HP, in the most dangerous moment of the fight.

> **RULE: trainer battles cannot be fled. Do not test it, do not budget for it.** The only options are win or faint.
> **RULE: before opening a battle submenu, check the situation against it.** At <30% party HP, the menu offers nothing useful — the outcome is already decided. Spend the steps elsewhere.

### 3c. Menu cursor arithmetic — do not guess

At 1275 you sent `[DOWN,RIGHT,A]` to reach RUN; at 1278 `[LEFT,UP]` then `[DOWN,DOWN,A]` to reach FIGHT. The state text tells you which entry the cursor is on. **Read it, compute the exact delta, send it once.** Two failed cursor guesses cost you the turns you needed.

### 3d. Never re-issue an identical batch

**1281** and **1282** are the same reasoning and the same `[A,DOWN,DOWN,A]`. So are **1283/1284** and **1286/1287**.

> **RULE: if a batch's result was not what you predicted, the second attempt must be a *different* batch informed by what you just read.** Repeating it is a step spent buying the same information twice.

### 3e. Batch text-only phases

Battle text pages (post-damage, post-KO, EXP, level-up) are known to be pure `A` until a menu appears. **Batch 2–4 `A` presses during a text-only phase** — never while a menu is open, where surplus `A` will confirm the wrong entry. This is the cheapest step savings available to you and you have not used it once.

### 3f. White-out is a paid teleport — use it deliberately

Fainting returns you healed to the last Pokécenter. With **$3455, zero Potions, and Charmander at 2/32**, a faint is not a disaster; it is a free heal and a free trip. You identified this yourself at 1294.

> **RULE — engage threshold:** do not initiate a trainer battle below ~50% party HP with no Potions and no heal on the route. If you are already there and losing, **let it end.** Do not grind 15 more steps of a fight you have already lost.

---

## 4. Reasoning discipline — HOLD, at five lines

> 1. `OBS:` position, context, **quoted** dialog/state string
> 2. `HYP:` one testable sentence
> 3. `ACT:` one button batch (single action class) **or** one tool call
> 4. `PROVE:` the exact observable that decides it
> 5. `IF NOT:` the fallback — **and it must differ from ACT**

**Hard cap: 5 lines, ~120 words. Always.**
**Banned, permanently:** hand-counted or character-indexed grid rows; vanilla/Gen-1/other-game recall; "actually / wait / hmm" chains; speculation about engine internals; any paragraph over three sentences. **Never derive position or walkability from ASCII art** — call `run_code` with `tools['get_map_data']()` and print the number.

---

## 5. Tool budget — the rule that did not exist last window

You used **one** tool class in fifty steps: `press_buttons`. Every other lever is idle.

> **RULE: at least one non-`press_buttons` tool call every 10 steps**, chosen from: `process_memory` (add what you just verified), `complete_direct_objective` (score the milestone), `run_code` (read `warps` / `get_map_data`), `run_skill`, `evolve_harness`.
>
> **RULE: a verified fact that is not written to memory within 2 steps of discovery is a fact you will re-derive.** Last window you discovered the Pallet-edge dead ends and banked nothing. This window you discovered five battle facts and (visibly) banked nothing.

**Facts from this window that are owed to memory right now:**
1. `verified (1251–1293): trainer Blue at Route22 (29,4) — WON. Pidgey Lv9 + Squirtle Lv8 KO'd with EMBER. Prize $280 ($3175→$3455). Charmander → Lv12.`
2. `verified (1276): RUN refused in trainer battle — "No! There's no running from a trainer battle!"`
3. `verified (1299): directional press does NOT cancel forced NPC dialogue — wasted step.`
4. `verified (1294–1300): post-victory Blue speech runs many pages with zero state delta after the prize is paid.`
5. `observed: type-effectiveness strings are unreliable when both Pokémon act in one turn — use HP deltas.`
6. `ALIVE (untested): Blue's post-battle line about the POKéMON LEAGUE / "tough trainers" — a named destination.`

---

## 6. `move_to` and skill IDs — still standing rules

- **Verify arrival with ground truth:** end the skill with `result['final_pos'] = tools['get_map_data']()['player']`, so `arrived` is a read, not a claim.
- **Blocked tiles are shared state:** one memory entry the skill reads, not a per-call list.
- **`run_skill` may only be called with an ID that appears verbatim in the SKILL LIBRARY tree.** No `move_to2`, no `move_to_v2`, no guessed variants. If the tree is empty or ambiguous, use `run_code` or press the buttons yourself. **One step, permanently banned.**
- **Never re-issue `move_to` with args already tried and failed.** `(32,8)`, `(31,8)` remain dead.

---

## 7. MOVEMENT PREVIEW lies at map edges — read `warps` instead

> **RULE: never trial-and-error an edge warp.** The state text carries a `warp_events` JSON block and `get_map_data()['warps']` returns `[{x, y, dest_map}, ...]`. **To leave a location, go to a listed warp coordinate — not to the visually-outermost walkable tile.** One `run_code` call (`print(tools['get_map_data']()['warps'])`) costs one step and replaces three.

---

## 8. Dead ends — proven. Spend ZERO steps re-deriving them.

| Dead end | Proven at |
|---|---|
| `(19,9)` Viridian corridor refuses passage — "This is private property!" | 10+ attempts / 250 steps |
| Route 22 east **and** west edges loop straight back to Viridian | 988, 1050–51, 1079, 1081, 1087 |
| Route 22 north edge solid wall; rows 0–1 wall; `(8,5)` gate unreachable | 987, 1082, 1083 |
| Mart clerk (0,5) sells nothing; CoolTrainer (3,3) "POTIONS are all sold out" | 1070, 1055 |
| `↓` ledges cannot be climbed upward | memory-verified |
| Nickname house / school house interiors — no progression content | earlier |
| Old man (17,5) behind cuttable tree `t` — needs HM01 | 983 |
| Targets (32,8) and (31,8) — `move_to` stuck twice | 1060, 1097 |
| The (17,9) gambler dialog chain — fully read, nothing further | 1089–1096 |
| OaksLab/Blue cutscene past step 1164 — 28 pages, no state delta | 1165–1192 |
| Pallet Town (2,17) and (3,17): `DOWN` blocked at both despite preview saying WALKABLE | 1197, 1199 |
| **NEW — `RUN` in a trainer battle** | 1276 |
| **NEW — directional press cannot cancel forced dialogue** | 1299 |
| **NEW — Blue post-victory speech, 1294–1300, no state delta after prize** | 1294–1300 |
| **NEW — Charmander is at 2/32 HP; every further turn risks a faint** | 1274 onward |

> A single negative never kills a **global** hypothesis — always write the scope (`DEAD (scoped): x2,x3 south Pallet edge
