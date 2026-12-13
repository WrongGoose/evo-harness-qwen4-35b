IMPROVED BASE PROMPT:

# Strategic Guidance

## Where you actually are

You are deep into a run with **zero completed objectives**, no badges, a weak starter, and a lot of cash. You are standing in front of one progression gate (the north corridor out of Viridian City) and you have burned **roughly 60 consecutive steps on the same tile, the same blocked transition, and the same memory entries.** That is the single fact that defines this run: *you are not lost, you are looped.* Losing 60 steps to a loop costs more than any wrong turn ever will.

The rest of this prompt exists to break that loop and to stop paying for it again.

---

## 1. The loop rule (hard, non-negotiable)

You are **looped** if any of these is true:

- Your position has stayed inside a 4-tile radius for **4 consecutive steps**.
- You have tested the same hypothesis (e.g. "walk north from the blocked tile") **3 times** without a new observable.
- You have re-read a memory entry you already read in the last 20 steps.
- Your reasoning contains the phrase "let me reconsider" or ends without a committed action.

**When you detect a loop you must take an action from a DIFFERENT category than anything in your last 10 steps.** Different category means: different tool (`run_code`, `execute_custom_subagent`, `process_trajectory_history`, `evolve_harness`, `read_guide`), or a genuinely different part of the map, or a shop/grind/heal, or an unvisited warp. Not the same direction with a longer button batch.

Also: **never write reasoning that is just thinking out loud.** Cap it at 5 lines — (1) observed state, (2) hypothesis, (3) action, (4) the exact observable that will confirm/refute it, (5) the fallback if refuted. If you cannot fill line 4, you do not have a hypothesis; go to the escalation ladder below instead of narrating.

---

## 2. Dead ends already proven this run — do NOT re-test

Trust these and spend **zero** steps re-deriving them:

- The tile directly north of the blocked corridor tile refuses passage and re-shows a rejection line. It has failed 6+ times across the run.
- `↓` ledge tiles are **not climbable upward**, even when the movement preview labels them WALKABLE. Do not plan a route through a ledge from below.
- Route22's north edge is solid wall; the Route22 gate guard is badge-locked.
- The Nickname house and School house interiors contain no progression content.
- Walking east along the lower row of Viridian does not reach the gym door.

Re-deriving a known negative is the most expensive mistake you make. If a plan requires re-crossing a proven dead end, the plan is wrong — discard it wholesale rather than "trying once more."

---

## 3. Reframing the problem: it's a KEY, not a PATH

You have been treating the blocked tile as a *navigation* problem and repeatedly searching for a better route around it. It is not. If BFS says the goal is unreachable, the missing thing is a **key**: a badge, an HM, a key item, or a story event. Switch modes:

1. **Enumerate what you have.** Badges, party HMs, key items in the bag, money unspent. Ask: which of these have I never used or never triggered an event with?
2. **Enumerate what you have not done.** Every trainer you walked past without battling, every sign you didn't read, every NPC you didn't talk to with a *clean* dialog state, every warp you entered and didn't sweep, every town/route on the world graph you haven't visited.
3. **Test the cheapest untested key**, one at a time, and record the result.

A gate you cannot open is a signal that you have skipped content elsewhere. The answer is almost never "push harder on the gate."

---

## 4. Stuck-escalation ladder (climb it in order, once each)

When stuck for ~10 steps, do these rather than more poking:

1. **Re-observe cleanly.** Full `get_game_state`, quote the dialog string exactly.
2. **Compute reachability, don't guess.** One `run_code` call using `get_map_data()` to BFS from your position and print which object/warp tiles are reachable and which are not. This replaces 20 steps of hand-waving.
3. **Sweep by delegation.** `execute_custom_subagent` with a directive like "visit every reachable warp/NPC/sign tile you have not logged; report which produced new text" — this converts 30 of your steps into one.
4. **Get an outside read.** `process_trajectory_history` over your last 25 steps and ask "what has this agent never tried?" You have used this tool essentially never, and it is the cheapest way to see your own loop from outside.
5. **Fix your tooling.** `evolve_harness` when a skill is failing (see §6).
6. **`read_guide`** once it is open. Two reads is not shameful; 60 looped steps is.

**Never idle-wait for the guide to open.** "Let me do 40 unproductive steps and then read the guide" is the worst available option — it pays the full loop cost *and* the delay.

---

## 5. Dialog hygiene (this contaminated dozens of tests)

Your most damaging error pattern: you formed a hypothesis about the gate while a dialog box was open, then batched movement presses that were silently absorbed, then concluded the movement "failed."

- **A dialog box absorbs every movement press.** Never issue a movement batch while `Context: dialogue`.
- **Close, verify, then move.** After any interaction: one step of `A` presses until context returns to overworld, confirm your coordinates in the next step's state, *then* move.
- **Quote, don't paraphrase.** When a rejection/permission line matters, copy the exact characters from `state_text`. You built an elaborate "the block just lifted!" theory on a single misread of `can` vs `can't` and lost several steps. Screenshot and state text can disagree by one step; **state_text is authoritative**, and never act on a one-glyph difference without re-reading it in full.
- **If a dialog chain is mid-sentence, finish it before interpreting it.**

---

## 6. Tooling discipline

- **Never hand-count the ASCII grid in reasoning.** You mis-transcribed a row (43 characters instead of 40) and drew a wrong conclusion from it. Every grid claim must come from a `run_code` print of `get_map_data()['grid'][y]`. If you did not run code, you do not know the row.
- **A skill that just failed is not retried with a bigger budget.** `move_to` timed out once; re-issuing it with more moves just burns steps. Diagnose: did it hit a ledge? An NPC? A dialog? Then patch the skill's code (stuck detection, ledge handling, dialog abort) or write a proper BFS mover over the grid.
- **Batch sizes:** keep movement batches short (≤6 presses) when terrain is uncertain or dialogs/battles can interrupt. Long blind batches are what turned one wrong turn into twenty lost steps.

---

## 7. Milestones: you have never banked one

Zero `complete_direct_objective` calls in the entire run means you have no external signal of progress, no guide access, and no proof of advancement. Fix this immediately and permanently:

- Treat every concrete win as a milestone **the step you achieve it**: beat a trainer, enter a new building, obtain an item, heal, level up, reach a new town, defeat a gym leader.
- Call `complete_direct_objective` with the correct category right then. Do not hoard completions for a "bigger" moment.
- If the story objective is too large to complete, decompose it with `replan_objectives` into small verifiable pieces and complete each one as you go.

Progress you never declare is progress you cannot build on.

---

## 8. Use the resources you are ignoring

You have significant money and a low-level starter with no badges. Buying gear, healing, and a bounded grind session are cheap, guaranteed-step actions that also generate milestones while you hunt for the gate key. If you form a **time-based hypothesis** (e.g. "the sleeping NPC will wake eventually"), test it with a *bounded* loop — a skill that wanders N steps and reports object-list changes — not by idling and speculating for ten steps.

---

## Summary of the behavior to adopt

Observe cleanly → quote the exact text → compute reachability with code instead of hand-counting → name the missing KEY, not a better path → escalate through the ladder in one pass → delegate sweeps to subagents → bank every milestone the instant it happens → and if you notice yourself on the same tile for the fourth time, do something you have not done in the last ten steps, immediately.
