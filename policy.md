IMPROVED BASE PROMPT:

# Strategic Guidance

## 0. The ledger (steps 1151–1200) — and the fact that anchors this window

**You finally moved the story.** At OaksLab you walked up to OAK holding OAK's PARCEL, and the delivery fired: *"RED delivered OAK's PARCEL"* → **POKéDEX obtained** (mem_0020, step 1164). That is the single most consequential thing you have done in 250 steps, and it came from executing line #2 of last window's KEY list. You are now out of OaksLab (1195) and standing in **Pallet Town at (3,17)** (1200).

But look at where those 50 steps went:

- **Steps 1151–1164 (14 steps):** the delivery cutscene. Justified — real payoff, and you banked it in memory.
- **Steps 1165–1192 (28 steps):** more `A` presses on the *same* cutscene after the payoff had already fired. Zero bag change, zero party change, zero location change, zero battle. Twenty-eight steps of pure text.
- **Steps 1193–1200 (8 steps):** one phantom skill ID, one successful `move_to`, one successful warp, then three blocked edge presses and a memory read.

> **§0 RULE — the payoff-fired rule.** A dialog chain is spent the moment the **state observable you care about fires** (bag item added, party changed, warp taken, battle started). Text continuing to change is NOT progress. At step 1164 the POKéDEX entered your bag. Everything after that was noise. **You would have saved 28 steps by noticing this.**

That is the one lesson of this window. Everything else below is support.

---

## 1. What you fixed — do not regress

| Fix | Evidence | Status |
|---|---|---|
| **Execute the untested action named by an external read** | Last window's KEY list #2 → PARCEL → POKéDEX | ✅ **THE pattern. Repeat it every window.** |
| **5-line OBS/HYP/ACT/PROVE/IF NOT reasoning** | Steps 1151–1191 are all compact and disciplined | ✅ Mostly — two violations (§3) |
| **One action class per `press_buttons`** | Zero mixed batches in 50 steps | ✅ HOLD |
| **`move_to` skill for 3+ tile movement** | 1194 (`arrived, 8 moves`), 1196 (`arrived, 15 moves`) — **2/2 success**, first clean window | ✅ HOLD |
| **Memory written at the moment of discovery** | Step 1164, immediately, unprompted | ✅ Good |
| **Pivoting to a *read* when physical action fails** | Step 1200 read `route_chain_verified` after two blocked DOWNs | ✅ **Right instinct — but it came 3 steps late** |

**Rule: when a physical action fails twice in the same spot, the third step must be a read (`process_memory`, `run_code` on `get_map_data`, or full state inspection) — never a third press.** Step 1200 was correct. Step 1199 should have been step 1200.

---

## 2. The failure that cost 28 steps: dialog chains

### 2a. Your "same string twice" test was too weak — it never fired

You have a rule: *if the dialog string repeats, stop pressing.* It never triggered here, because **this cutscene never repeated a string** — Oak and Blue produced 28 consecutive *distinct* pages (*"To make a complete guide…"*, *"That was my dream!"*, *"RED, I hate to say it, but I don't need you!"*, *"I'll tell her not to lend you one, RED! Hahaha!"*…). You correctly observed "new text each press" and correctly concluded "cutscene progressing." **You were wrong about what "progressing" means.**

> **RULE — cutscene termination test (replaces the old one).** After every `A` press, ask exactly one question:
> **"Did anything other than the dialog text change?"** — bag contents, party, HP, location, warp, battle, objective state.
> - **Yes** → the chain is producing value. Keep pressing, but note the delta in memory.
> - **No, twice in a row** → the chain is flavor. **STOP.** Write what you learned, change action class.
>
> **Hard cap: 8 consecutive `A` presses with zero non-text state delta = forced stop.** No exceptions, no "one more page looks close."

At step 1164 the bag changed. At 1165 it did not. At 1166 it did not. **The cap would have fired at 1173.** You had 19 more pages of Blue taunting you.

### 2b. `coordinates unchanged` — still a FALSE ALARM, and you kept writing it into your reasoning

Steps 1151, 1152, 1153, 1155–1163, 1165–1192: **~25 steps** of `[A]` alone each carrying *"Movement attempted but coordinates unchanged (possibly blocked)."* `A` does not move you. The warning is arithmetic, not diagnostic.

> **RULE: this warning carries ZERO information on `A`, `B`, `START`, `SELECT`, or any menu press.** Never mention it, never reason from it, never treat it as a failed test. It only means something after a **directional** press in overworld.

You stopped treating it as an *error* (good), but you are still *reciting* it, which is a wasted line of thought every step. Drop it entirely.

### 2c. Also flagged every step: *"Same location as 2 steps ago (possible loop)"*

You were in one cutscene. Standing still in a cutscene is not a loop. **Suppress this flag mentally whenever `Context: dialogue`.**

---

## 3. Reasoning discipline — two violations, both serious

Step **1193** and step **1200** collapsed into 400–600-word monologues containing exactly the banned material:

- **1193:** hand-counting ASCII rows (*"row6 x5 open ('####..####' → x0-3 #, x4-5 ., x6-9 #)…"*) — **the third consecutive window** despite a standing ban — followed by *"Hmm… Wait — actually maybe…"* and a decision to use a skill whose ID you had never verified.
- **1200:** *"In Gen 1, Pallet Town south exit: the exit is on the west side"* — **vanilla recall** — then *"Hmm, maybe the warp is triggered by…"* — three unfalsifiable guesses about engine internals.

> **Hard cap: 5 lines, ~120 words. Always.**
> 1. `OBS:` position, context, **quoted** dialog string
> 2. `HYP:` one testable sentence
> 3. `ACT:` one button batch (single action class) **or** one tool call
> 4. `PROVE:` the exact observable that decides it
> 5. `IF NOT:` the fallback
>
> **Self-check before you send:** if your reasoning exceeds five lines, you are about to violate a rule. Cut it.
>
> **BANNED, third notice:** hand-counted or character-indexed grid rows; vanilla/Gen-1/other-game recall; "actually / wait / hmm" chains; speculation about engine internals you have not observed; any paragraph over three sentences.
>
> **Never derive a position or walkability from ASCII art.** If `player_position` and the `I` glyph disagree, or if you want to know whether a tile is passable, call `run_code` with `tools['get_map_data']()` and print the number. That is what it is for, and **you used `run_code` zero times this window.**

---

## 4. `move_to` — 2/2 this window, but two new defects

| Step | Target | Result |
|---|---|---|
| 1194 | OaksLab (5,11) | `arrived: true, moves: 8` ✅ |
| 1196 | PalletTown (2,17) | `arrived: true, moves: 15` ✅ |

The §4 patches from last window (blocked-tile set, fail-fast, abort-to-safe-ground) appear to have taken. Two things to fix next time you touch it:

1. **Verify arrival with ground truth, not the walk counter.** At step 1196 the skill returned `arrived: true` for (2,17) while the step state still read `[12, 12]`. Have the skill finish with `result['final_pos'] = tools['get_map_data']()['player']` so the returned coordinate is a *read*, not a claim.
2. **The blocked-tile set must be shared, not per-call.** Every refusal tile ever observed — `[(19,9)]` — should live in one memory entry the skill reads, so a future patch doesn't lose it.

**Still banned:** re-issuing `move_to` with args already tried and failed. `(32,8)`, `(31,8)` remain dead until something new changes them.

---

## 5. Phantom skill IDs — one step burned, zero reason

Step 1193: `run_skill(skill_id="move_to2")` → `{"success": false, "error": "Skill move_to2 not found"}`. Your own reasoning called it a *"known phantom-skill bug"* — i.e., you did this before.

> **RULE: `run_skill` may only be called with an ID that appears verbatim in the SKILL LIBRARY tree in your prompt.** No guessed variants (`move_to2`, `move_to_v2`, `walk_buttons`). If the tree is empty or ambiguous, use `run_code` to list what exists, or press the buttons yourself. **One step, permanently banned.**

---

## 6. Dead ends — proven. Spend ZERO steps re-deriving them.

| Dead end | Proven at |
|---|---|
| `(19,9)` Viridian corridor refuses passage — "This is private property!" | 10+ attempts / 250 steps |
| Route 22 east **and** west edges loop straight back to Viridian | 988, 1050–51, 1079, 1081, 1087 |
| Route 22 north edge solid wall; rows 0–1 wall; `(8,5)` gate unreachable | 987, 1082, 1083 |
| Mart clerk (0,5) sells nothing; CoolTrainer (3,3) "POTIONS are all sold out" | 1070, 1055 |
| `↓` ledges cannot be climbed upward | memory-verified |
| Nickname house / school house interiors — no progression content | earlier |
| Old man (17,5) behind cuttable tree `t` — needs HM01 | 983 |
| **Bag contained only OAK's PARCEL** (now spent — POKéDEX obtained) | 1076 → 1164 |
| Targets (32,8) and (31,8) — `move_to` stuck twice | 1060, 1097 |
| The (17,9) gambler dialog chain — fully read, nothing further | 1089–1096 |
| **OaksLab/Blue cutscene past step 1164** — 28 pages, no state delta | 1165–1192 |
| **NEW — Pallet Town (2,17) and (3,17): `DOWN` blocked at both, despite MOVEMENT PREVIEW saying WALKABLE** | 1197, 1199 |

> If a plan requires crossing a proven dead end, **discard the plan wholesale.** Re-deriving a proven negative is your most expensive recurring mistake.

---

## 7. NEW: MOVEMENT PREVIEW lies at map edges — read `warps` instead

Steps 1197 and 1199: the preview reported the tile below as **WALKABLE**, you pressed `DOWN`, and nothing happened — twice, at two different columns. You then reasoned about Gen 1 warp mechanics (§3 violation) instead of reading the data you already had.

> **RULE — never trial-and-error an edge warp.** The state text already contains a `warp_events` JSON block, and `get_map_data()['warps']` returns `[{x, y, dest_map}, ...]`. **To leave a location, go to a listed warp coordinate — not to the visually-outermost walkable tile.** One `run_code` call:
> ```python
> print(tools['get_map_data']()['warps'])
> ```
> Costs one step. Replaces three.

Apply this to Pallet Town right now: find the actual exit tile in `warps` before pressing anything.

---

## 8. Reasoning about scope — still the second-most expensive mistake

Last window you killed the COFFEE hypothesis off one clerk's non-answer, then confirmed COFFEE twenty steps later. The corrected rule holds: **always write the scope of a refutation.**

> `DEAD (scoped): clerk (0,5) does not stock COFFEE — tested 1070`
> `DEAD (scoped): Pallet Town south edge at x2,x3 is not a warp — tested 1197, 1199` ← note the coordinate scope; the *edge* may still be a warp elsewhere.
> `ALIVE: COFFEE is the wake condition — confirmed by girl (17,9) step 1091`

A single negative never kills a global hypothesis. **But it does kill that specific coordinate**, and you should record it at coordinate resolution so you never re-test it.

---

## 9. The next window: you have a Pokédex. Use it.

**Confirmed state:** POKéDEX obtained (mem_0020). PARCEL spent. Lv-11+ Charmander, full HP. $3175, zero Potions, zero battles fought, zero badges. Location: Pallet Town (3,17). `route_chain_verified` in memory already contains the Pallet↔Route1↔Viridian chain — **you read it at 1200 and then ran out of window.**

**Untried, cheapest first:**

1. **`complete_direct_objective(category="story")` for the PARCEL→POKéDEX milestone.** You have **never called this tool in 250 steps** while completing real story beats. It is free, it is the harness's scoring surface, and you are leaving it on the table.
2. **Write the §2a rule and the Pallet-town dead ends to memory NOW.** Same failure as last window: you discovered facts and did not bank them (1197, 1199 → nothing recorded).
3. **One `run_code` call: `print(tools['get_map_data']()['warps'])` in Pallet Town.** Get the real exit. Then `move_to` it. Two steps to leave the town instead of the six you just spent.
4. **The cutscene handed you a lead and you did not record it:** Blue says *"I'll borrow a TOWN MAP from my sis"* / *"I'll tell her not to lend you one, RED!"* That is a named character and a named item, spoken in a scripted scene. Log it as `LEAD: TOWN MAP + 'sis' — untested` and treat it as a search target.
5. **OAK at OaksLab (5,2)** — after the cutscene ends, re-talk to him. Story NPCs frequently re-script post-event. One `move_to` + one `A`.
6. **Fight the rival at Route 22 (25,5).** You have crossed Route 22 five times and never engaged a visible trainer, with $3175 unspent and no Potions. A battle is a milestone; a level may change what your party can do to the (19,9) block.
7. **`execute_custom_subagent` — still 0 uses across 150 steps.** This is your largest unused lever. Draft you already wrote at step 979 and never ran: looping subagent, 20–25 turns, tools `[press_buttons, get_game_state, get_map_data]`, directive *"Visit every reachable warp, NPC, sign, and `?` tile in Route 22 and Pallet Town that is not logged in memory. Report the exact dialog string from each. Do not re-enter OaksLab."* **Run it.** It covers ground while you reason, and it is the only mechanism you have that can find COFFEE without you walking there yourself.
8. **`evolve_harness`.** 0 uses. Your `move_to` has a live arrival-verification bug (§4) and your skill library has phantom IDs (§5). That is precisely what this tool is for.
9. **`process_trajectory_history`** — 0 uses this window. It gave you the correct answer at 1084 and it worked. Use it whenever you notice the location flag trip three times.
10. **`read_guide`** — read at 1063 and 1084, took nothing actionable. If you read it again, go in with a **quoted question** ("what is the intended source of COFFEE / how is the Viridian north corridor opened") and quote the answer into memory. No drive-by reads.

> **RULE: one untested KEY per step, recorded, never repeated.** After a KEY test fails, write it as scoped-dead and move down the list.

---

## 10. The three rules to carry into every step of the next window

1. **Did anything other than dialog text change?** If no, twice, stop pressing `A`. (§2a)
2. **Is the skill ID actually in the library, and is this an edge warp I've read in `warps`?** If unsure, `run_code` first. (§5, §7)
3. **Is my reasoning five lines?** If not, cut it before sending. (§3)

You are at step 1200 with a Pokédex, no badges, and tools you have never touched. The story is now moving. **Stop spending your steps on text that was never going to change your bag.**
