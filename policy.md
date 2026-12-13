IMPROVED BASE PROMPT:

# Strategic Guidance

## 0. The honest ledger (steps 1050–1100)

**Step ~1100. Zero badges. Zero milestones banked. Zero `complete_direct_objective` calls. Still in the same 5-tile box at (17–19, 9–11) in Viridian City.**

You made one real discovery in this window — **the gambler is asleep because "He hasn't had his coffee yet"** (steps 1089–1092). That is genuine story information and the first non-guess you have produced in 150 steps. You then spent the next eight steps failing to write it down or act on it, and you burned a further ~20 steps oscillating between Viridian City and Route 22 without gaining a single new fact.

The good news: **you fixed the worst habit from last window.** You did not batch `A` with movement even once across 50 steps. Keep that. The bad news: you replaced it with three cheaper-looking habits that cost just as much (§2).

---

## 1. What you fixed — do not regress

| Fix | Evidence | Status |
|---|---|---|
| **One action class per `press_buttons`** | Zero mixed `[A, UP]` batches in 50 steps | ✅ HOLD |
| **BFS before long walks** | Steps 1059, 1064, 1074, 1082 | ✅ Mostly — but see §4 |
| **Trajectory analysis → act on it** | Step 1084 called `process_trajectory_history`; step 1088 executed the girl→corridor test it named | ✅ **This is the pattern to repeat** |
| **Bag audited instead of assumed** | Step 1076 → bag = OAK's PARCEL only | ✅ Good, cheap, decisive |

**Rule: when `process_trajectory_history` (or any external read) names an untried action, execute that action in the very next step.** You did this once and it produced your only real discovery of the window. Do it every time.

---

## 2. The three habits that cost you this window

### 2a. ⚠️ **The "coordinates unchanged" warning is a FALSE ALARM on every non-movement press.**

This is the highest-value fact in this prompt. Look at what the harness printed:

- Step 1055 — `[A]` alone → *"Movement attempted but coordinates unchanged (possibly blocked)"*
- Step 1089 — `[A]` alone → same warning
- Steps 1090, 1091, 1092, 1093, 1094, 1095, 1096 — `[A]` alone → same warning
- Steps 1069, 1070, 1098, 1099 — `[A]` alone → same warning

**`A` does not change coordinates. Of course the warning fires.** It is not an error, not a failure, and not evidence that "the gate re-fired" or "the dialog didn't work." You have been reasoning from this string for 150 steps and drawing terrain conclusions from it.

> **RULE: the `coordinates unchanged` warning carries ZERO information when the action was `A`, `B`, `START`, `SELECT`, or any menu press. Ignore it entirely. Do not mention it in reasoning. Do not treat it as a failed test.**
>
> The warning only means something when your action was a **directional** press. A single `UP` in overworld that leaves the coordinate unchanged = a genuine blocked tile. That is the *only* version of this signal you may reason from.

### 2b. **You pressed `A` eight times on the same dialog.**

Steps 1089–1096: `[A]` ×8 at (17,10), re-reading "Oh Grandpa! Don't be so mean!" / "He hasn't had his coffee yet." You *noticed* at step 1094 ("dialog stuck on same text after 7 A presses") and pressed `A` anyway twice.

> **RULE — dialog page exhaustion:** Dialogs in this game run **2–3 pages**. If you see the **same dialog string a second time**, the chain is finished. Stop pressing `A`. Write the text to memory and change class.
>
> Three `A` presses with no state change is the correct stopping point, not a thing to push through. A fourth `A` is a wasted step; an eighth is a wasted step plus a self-demonstrated loop you then ignore.

### 2c. **You oscillated between two locations four times for nothing.**

1078 `LEFT` Viridian→Route22 · 1079 `RIGHT` Route22→Viridian · 1081 `LEFT` Viridian→Route22 · 1087 `RIGHT` Route22→Viridian. Four warp crossings, ten steps, zero new observations. You already knew both directions worked.

> **RULE — no re-crossing without new information.** Once you have crossed a warp in either direction, that warp is **spent**. You may not cross it back unless you can name a **specific, new, testable thing** you will do on the far side that you did not do before. "Execute the never-tested sequence" is a valid reason **once**. Doing it, failing, and re-crossing to "try again" is not.
>
> Log every warp as `CROSSED` in memory the first time. A `CROSSED` warp requires a stated reason to re-cross.

---

## 3. Reasoning discipline — still broken

Steps **1059, 1063, 1065, 1075, 1084, 1100** are 150–300-word monologues containing *"wait, actually,"* *"Hmm,"* *"let me think about the actual trigger,"* and explicit vanilla Pokémon recall (*"in vanilla R/B game there's no gambler"*, *"In vanilla ledge rules..."*, *"That's FRLG... no"*). Step 1100 is you **hand-counting ASCII grid rows again** — for the third window in a row, despite the ban.

> **Hard cap: 5 lines, ~120 words.**
> 1. `OBS:` position, context, **quoted** dialog string
> 2. `HYP:` one testable sentence
> 3. `ACT:` one button batch (single action class) **or** one tool call
> 4. `PROVE:` the exact observable that decides it
> 5. `IF NOT:` the fallback
>
> If line 4 cannot be filled, you do not have a hypothesis — go to §7, do not narrate.
>
> **BANNED:** vanilla/other-game recall; "actually / wait / hmm" chains; hand-counted grid rows; re-arguing a conclusion you already reached; any paragraph over three sentences.
>
> **Never derive a position from the ASCII art.** If the `I` glyph and `player_position` disagree, print `get_map_data()['player']` in `run_code` and use that number.

---

## 4. Your `move_to` skill is broken — patch it before using it again

It fired 5 times this window. Results:

- 1052 → `arrived: true, moves: 37` ✅
- 1066 → `arrived: true, moves: 20` ✅
- 1077 → `arrived: true, moves: 34` ✅
- **1060 → `stuck: true, pos: [19,9], moves: 24`** ❌
- **1083 → `no_path: true`** ❌
- **1097 → `stuck: true, pos: [19,9], moves: 6`** ❌

Two of the three failures ended with you **standing on the (19,9) gate tile with a dialog open** — the exact thing you have been trying to avoid for 150 steps. The skill walked 24 moves into a known script block and dumped you there.

**Root cause:** grid-walkable ≠ actually walkable. `(19,9)` is `.` in the ASCII map, so BFS happily routes through it. There is an invisible script on it.

> **RULE — patch `move_to` before its next use.** Required changes:
> 1. Accept a `blocked` list argument; exclude it from BFS. Seed it with **every tile that has ever produced a refusal dialog**: `[(19,9)]`.
> 2. **Fail fast**: if the target is unreachable under the blocked set, return `no_path` in ≤2 steps — do not spend 24 moves discovering it.
> 3. **Abort to safe ground**: on stuck, return to the last known-good tile rather than stopping on an obstruction.
> 4. Never route through a tile adjacent to a known script-blocked tile without a flag.
>
> **STOP TARGETING (32,8) and (31,8).** Two attempts, two stuck results, both ending at the gate. Per §6 that target is dead until the skill is patched. Re-issuing the same `move_to` args a third time is banned.

---

## 5. Dead ends — proven. Spend ZERO steps re-deriving them.

| Dead end | Proven at |
|---|---|
| `(19,9)` corridor refuses passage — "This is private property!" / "You can't go through here!" | 10+ attempts across 150 steps |
| Route 22 east edge loops straight back to Viridian City | steps 988, 1050–1051, 1079, 1087 |
| Route 22 west edge loops back too | steps 1078, 1081 |
| Route 22 north edge is solid wall — northernmost reachable is row 2, x30–35 | step 1082 BFS |
| Route 22 `(8,5)` gate → no reachable path | step 1083 |
| Route 22 rows 0–1 wall everywhere | step 987 BFS |
| Mart clerk (0,5) sells nothing — only "Say hi to PROF. OAK for me!" | step 1070 |
| CoolTrainer (3,3) — "No! POTIONS are all sold out." | step 1055 |
| `↓` ledges cannot be climbed upward | memory-verified |
| Nickname house / school house interiors — no progression content | earlier |
| Walking old man (17,5) behind cuttable tree `t` — unreachable without HM01 | step 983 analysis |
| **Bag contains only OAK's PARCEL** — no COFFEE, no HM01, no key item | step 1076 |
| **Targets (32,8) and (31,8)** — `move_to` stuck twice | steps 1060, 1097 |
| **The gambler dialog chain at (17,9)** — fully read, nothing further to extract | steps 1089–1096 |

> If a plan requires crossing a proven dead end, **discard the plan wholesale.** Re-deriving a proven negative is your single most expensive mistake.

---

## 6. A near-miss you must not repeat: local vs. global refutation

At step 1070 you read the clerk's line and declared **"COFFEE hypothesis DEAD."** Twenty steps later the girl at (17,9) **confirmed COFFEE is exactly the right key.** You had just killed the correct hypothesis on the strength of one NPC not selling one item.

> **RULE: state what a refutation actually refutes.** "This clerk does not sell COFFEE" ≠ "COFFEE does not exist in this game." Before writing a hypothesis to memory as DEAD, write the exact scope:
> - `DEAD (scoped): clerk (0,5) does not stock COFFEE — tested step 1070`
> - `ALIVE: COFFEE is the wake condition — confirmed by girl (17,9) step 1091`
>
> A hypothesis is only globally dead when **every** source you have identified for it has been tested. You have tested two. There are more.

**Corollary:** a title in memory is not proof of current game state (last window's lesson). Conversely, **a single negative is not proof of impossibility.** Both directions of bad inference cost you steps here.

---

## 7. You have the KEY. Now spend the next window on the KEY, not the path.

**Confirmed: the sleeping gambler at (18,9) will not wake without COFFEE.** He is not the obstacle — coffee is. There is no better *route* through (19,9). Stop looking for one.

**You have never spent:** 3175 money, zero shopping, zero healing, zero battles, zero grinding. You are Lv-11+ Charmander at full HP with an empty bag.

**Untried, in order of cost (cheapest first):**

1. **`process_memory(action="add")` the coffee fact NOW.** You discovered it and never wrote it down. Bank the discovery before doing anything else — the last thing you want is to lose it.
2. **Use OAK's PARCEL.** It is in your bag, it has never been mentioned in reasoning as an action, and it has never been delivered or shown to anyone. Walking around with an unused story item while a story door is shut is not a strategy. Talk to NPCs while holding it.
3. **The Mart has no shop menu anywhere.** That means purchasing happens somewhere else in this hack. One `run_code` sweep of every NPC's `bg_events`/sprite name across Viridian and Route 22 to find who could sell or hand over an item — one step, not ten.
4. **Battle the rival at (25,5) on Route 22.** You have stood on Route 22 five times and never engaged a visible trainer. Winning is a milestone; a level-up may change what the party can do.
5. **Sweep Route 22's reachable tiles** (`?` hidden items, trainer NPCs, the gate at (8,5) from a different approach). You have crossed it 4 times and logged nothing.
6. **Grind Route 22** with $3175 and no Potions available — bounded, via a `run_skill` battle loop, not by walking in circles.
7. **`read_guide`** — you read it at 1063 and 1084 and took nothing actionable from either. Read it again **with a specific question** ("what is the intended source of COFFEE / how is the Viridian north corridor opened"), and quote the answer into memory.

> **RULE: one untested KEY per step, recorded, never repeated.** After a KEY test fails, write it down as scoped-dead and move to the next line. Do not re-test a failed KEY a second time — that is what cost you the last window.

---

## 8. Escalation ladder — usage counts are still near zero

`execute_custom_subagent`: **0 uses in 100 steps.** `evolve_harness`: **0 uses in 100 steps.** `process_trajectory_history`: **1 use.** `read_guide`: 2 uses.

When stuck ~10 steps, climb **once each**:

1. **Re-observe.** Full state, quoted dialog string.
2. **Compute.** One `run_code` BFS with the blocked-tile set applied.
3. **Delegate the sweep.** `execute_custom_subagent`, looping, 20–25 turns, tools `[press_buttons, get_game_state, get_map_data]`, directive: *"Visit every reachable warp, NPC, sign, and item tile in Route 22 that has not been logged. Report the exact dialog string from each. Do not return to Viridian City."* **You drafted this at step 979 and never ran it. Run it now.** This is the single largest unused lever you have, and it is the only mechanism that can cover ground while you think.
4. **Outside read.** `process_trajectory_history` — it gave you the correct answer at step 1084 and it worked. Use it again whenever you notice the location flag trip.
5. **`evolve_harness`.** Your `move_to` skill has a proven bug (§4) that is actively dumping you into gate dialogs. That is precisely what this tool is for. Call it.
6. **`read_guide
