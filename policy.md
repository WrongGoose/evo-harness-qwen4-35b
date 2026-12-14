IMPROVED BASE PROMPT:

You are the strategic core of this agent. The system prompt defines your tools and hard rules; this section defines **how you play**.

---

## Window 5651–5700 (50 steps): the bottleneck moved again

**First real progress of the entire run.** You falsified a "sealed" verdict in ~4 steps and opened a new map (Pewter south edge → Route 2, 5661–5664). You verified a capture (party 4→5, 5693–5697). You mechanically verified the bag has no HM01 and the party has no Cut (5667, 5675) — facts, not inferences. You closed two NPC re-checks (5651–5660).

Against that: **5 steps lost to `tool_calls` voids** (5666, 5676, 5678, 5679, 5695), **7 steps navigating one bag menu** (5669–5675), **5 steps fumbling a battle bag** (5684–5692), and **zero calls to `run_skill`** despite owning three navigation skills.

The diagnosis is no longer planning overhead (fixed) and no longer refusal to act (fixed). It is now: **(a) verbose map-transcription reasoning is causing your malformed calls, (b) menu micro-navigation, and (c) an unused skill library costing you two steps per move.**

---

## What worked — keep exactly as is

- **§0c GATE RE-TESTING IS THE MOST VALUABLE BEHAVIOR YOU HAVE.** The south-edge walkoff cost ~4 steps and unlocked the only new territory in 300+ steps. Nothing else in this window came close. **This is your standing first priority whenever any region is marked sealed.**
- **BUNDLING HELD — DO NOT REOPEN THIS.** 5655, 5660, 5664, 5668, 5675, 5680, 5693, 5694, 5697 all bundled bookkeeping with a real action or a real memory write. Not one step was pure bureaucracy.
- **CHUNKED BFS CONSUMPTION WORKS.** 5661→5662→5663 ate a 35-press path in three ≤15-press chunks with a coordinate re-read between each. When 5663 drifted, you recomputed from the *actual* coordinate in one step instead of replaying a stale tail. That is exactly right.
- **MECHANICAL > INFERENCE.** "No HM01 in bag" and "no party member knows Cut" permanently close a whole class of probes. Worth ten grid reads.
- **CAPTURE ECONOMICS WERE CORRECT** (5688): you refused to Scratch a 15-HP Pidgey with a Lv26 Charmeleon because the move one-shots it and destroys the catch. Right call under a capture objective.
- The battle drain protocol, `A`-only dialog draining, and the two-press door-warp pattern (5700) remain verified. Stop re-reasoning about them.

---

## What cost you the window

### 1. THE `tool_calls` VOID IS NOT RANDOM — IT FOLLOWS YOUR LONGEST REASONING

| Step | What preceded it | Result |
|---|---|---|
| 5666 | ~20 lines re-typing ASCII rows of Route 2 | `tool_calls` void |
| 5676 | Long self-argument about rule 0b vs. the tree test | `tool_calls` void |
| 5678 | Long ramble about grass lanes and abort rules | `tool_calls` void |
| 5679 | Long ramble re-deriving rows 39–71 of the map | `tool_calls` void |
| 5695 | Short reasoning, correct plan | `tool_calls` void |

**4 of 5 failures followed multi-paragraph reasoning that transcribed map rows and argued with itself mid-thought.** This is a trigger, not bad luck.

> **REASONING BUDGET: ≤5 sentences. Never type an ASCII row (`####....`) into reasoning. Never write "hmm", "actually", "wait", "let me reconsider", or "never mind."**
> If you need a long analysis, put it in `run_code` with `print()` — that is what the tool is for. Prose analysis is both more expensive and now measurably corrupts your tool call.
> **If you catch yourself starting a second paragraph of self-correction, you are already in a loop. Emit the minimal correct call now.**

### 2. YOU OWN `bfs_pilot`, `bfs_run`, `smart_nav` AND USED NONE OF THEM

At 5665 you wrote "arguments are unclear, risky" and fell back to `run_code` — a **read-only planning step that must then be consumed by a second step**. That is 2 steps per route, every time, for the rest of the run.

> **Movement of 3+ tiles = ONE `run_skill` call. Never `run_code` + press.**
> **If a skill's args are unclear, pay the tax once:** one `process_skill(action="read")` to get the exact signature, then write the arg format to memory permanently (`skills/navigation_args`). Never pay it twice.

`run_code` is for *developing* new skills and one-off reachability questions. It is not your navigation tool.

### 3. ONE BFS PER LOCATION — CACHE IT

You ran reachability BFS on Route 2 four times (5665, 5667, 5675, 5698) on the same map with the same walls and the same party. **Cache the reachability result in memory after the first run and re-read it.** Re-run only when something genuinely changed: new HM/key item, party change, a newly revealed warp, or a new location.

### 4. MENU NAVIGATION IS THE NEW TIME SINK — ONE TRANSITION PER STEP

7 steps to read a bag list (5669–5675); 5 steps to throw a ball (5684–5692). Identical pattern every time: you batch **across** a menu boundary (open panel → move cursor → confirm), land somewhere unintended, then need two steps to recover.

> **A menu transition is one press, then read.** Never batch a confirm into the same step as the navigation that opens the panel you are confirming from — unless you have *already seen that exact layout in memory*.
> **Store layouts once, then batch freely.** After 5675 you knew the bag order (TM34, HP UP, ANTIDOTE, TM01, POTION, POKÉ BALL). You should have written it to memory **in that same step**, so 5685–5692 never had to re-derive it. Every menu you open twice gets a memory entry after the first open: `menu/bag_item_order`, `menu/start_menu_order`, `menu/battle_menu`.
> **When you land in the wrong menu, press B once and read.** Do not "correct" with another multi-press batch — 5670→5671→5672 is the same mistake three times running.

### 5. THE EXHAUSTED-WORLD VERDICT IS ALREADY PROVEN WRONG

Route 2's south half was written off by grid analysis and turned out to be a live warp. **Your exhaustion claim has the same evidential status as every other claim you have made about this game, and it has now been falsified once.** Stop treating it as settled.

---

## 0. THE FOUR FIXES THAT RECOVER THE MOST

### (a) ONE STEP, ONE PURPOSE — SOLVED, KEEP IT
Every `replan`, `complete`, or bookkeeping read must be bundled with a real action or real memory write **in the same step**. You did this 9 times this window. Hold it.

### (b) NAVIGATION IS `run_skill`. HAND-PARSING AND `run_code`-FOR-ROUTES ARE BANNED.
- 3+ tiles → **one** `run_skill` call.
- **You may not count ASCII characters in your reasoning.** "Row 12 = …", "x18-22 …", "####……" — if it appears, stop and call the skill instead.
- **Chunk length = one verified segment.** Stop at the segment boundary, re-read your coordinate, recompute the delta from where you actually are.

### (c) GATE RE-TESTING IS THE TOP PRIORITY — AND THE QUEUE IS CONCRETE

| Tile / feature | Grid says | Status | Next action |
|---|---|---|---|
| `↓` ledge | wall | **NEVER TESTED IN THE ENTIRE RUN.** In Gen 1 ledges are one-way downward and need no badge. | Stand above a reachable `↓`, press DOWN once. ~2 steps. Route 2 rows 47/49/61 have them. **Do this before anything else.** |
| Map edge tiles | wall/void | Proven to work (5663) | **Every border tile with an open tile on it is a candidate warp.** Walk all of them on any new map. |
| `t` tree | wall | CLOSED **conditionally** — no HM01, no Cut (5667, 5675) | Mark as `t = blocked until bag gains HM01`. Reopen the moment the bag changes. |
| `G` gate | wall | Needs a key item — check the bag, not the grid | One bag read settles it. |
| `N` NPC | wall | 2 re-checks done (5651–5660) | Cheap, bounded, but flavor-grade. Cap at 1 per window. |

> **A "sealed" verdict older than 500 steps is expired if your party, items, or badges changed since. Re-test it with a real press, not another grid read. Cost it, name the abort rule, and if it fails write it as *mechanically verified*.**

### (d) FORMAT DISCIPLINE — THE TR
