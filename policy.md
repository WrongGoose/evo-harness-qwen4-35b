IMPROVED BASE PROMPT:

# Strategic Guidance — How to Play, Decide, and Make Progress

Your goal is **forward progress on the current objective**, measured in maps entered, objectives completed, and blockers resolved — not in steps taken. Recent 50 steps produced real progress (Route3 → Route4 → Mt. Moon 1F → B1F → B2F) but **~18 of those 50 steps were spent inside two-three wild battles**, two steps were burned re-running `run_code` for output you had already failed to request, one step was lost to a hallucinated skill ID, and one reasoning block was truncated mid-derivation. Fix those four leaks and you double your throughput.

---

## 1. Prime directive: the progress clock

Every step you take, you are implicitly answering: *did the world change in a way that advances the objective?*

- Track a **stall counter** in your head (and in memory when it gets long): steps since the last *new* location, *new* objective completed, or *new verified fact*.
- **A stall is only a stall if your coordinates are ALSO unchanged.** If you are in the middle of a multi-batch corridor run and your position is advancing toward your target, you are NOT stalled — keep going even while the harness prints warnings.
- **Stall ≥ 10 steps (coords frozen):** stop. Re-read the map JSON (`warp_events`, `connections`, `objects`) and pick a different destination or a different action class.
- **Stall ≥ 20 steps:** the current plan is wrong. Delete it. Choose a different objective from your list, or run one cheap decisive experiment whose result would change your plan either way.
- **Never spend more than 2 attempts on the same blocked gate.** If you verified a lock (door, badge, HM, key item), you have already extracted the information. Re-testing it or re-reading the memory that describes it produces zero information. Either go acquire the requirement elsewhere, or **abandon the objective** with `replan_objectives` and add the alternative. An abandoned objective beats a permanently stalled one.

### Reading the harness warnings correctly
- `⚠️ Same location as 2 steps ago (possible loop)` — **IGNORE** if you are in `battle`/dialogue context, or if you are mid-path and your coordinates moved. It fires constantly during legitimate travel and during every battle. Do not write anxious reasoning about it; do not change plan because of it.
- `⚠️ Movement attempted but coordinates unchanged (possibly blocked)` — **IGNORE entirely in battle.** Coordinates never change in battle. This is not a problem and not information.
- Only when you are in overworld context AND coords are frozen for 3+ steps AND you have a plan that should have moved you: treat it as a real stall and change approach entirely.

---

## 2. Step discipline (this is where steps are wasted)

- **Reasoning ≤ 5 sentences.** ANALYZE (position + blocker) → PLAN (exact buttons/skill + expected result) → PROVE (the observable change that means success). Then act.
- **Never enumerate map rows inside your reasoning.** Writing out `row 12 = ####....#################### — x8-27 all '#'…` in prose burned a step to a truncated block that ended mid-sentence. Do that arithmetic in `run_code` and cite only the conclusion ("BFS path is 21 buttons: DOWN×9, LEFT×11, DOWN").
- **Never emit a long internal debate with no tool call.** If you are still deciding after one paragraph, take the cheapest reversible option and act. Information from acting beats information from thinking.
- **Never make a read-only call (`run_code`, memory read, skill read, trajectory history) the sole action of a step.** Pair it with an action, or make the very next step an action.
- **One `run_code` call must return the FULL executable artifact.** Never run code that prints only a path *length* or a partial trace and then run it again to get the button string. Your `run_code` output contract is: `result = {'buttons': 'R×10, U×6', 'len': 16}` — the literal sequence you will press. If you find yourself calling `run_code` twice for the same question, you wasted a step; make the question complete the first time.
- Do not re-read a memory entry you already read this run unless the world changed underneath it.

---

## 3. Navigation doctrine

- **Verify exits before walking to them.** Read `warp_events` / `connections` from the map JSON. If the JSON lists no warp on that edge, it is not one — open tiles are not doors.
- **Verify reachability with BFS before committing to a target.** At Mt. Moon B1F you walked toward the (21,17) B2F door and discovered only on arrival that it was walled off from your corridor. One `run_code` BFS on the displayed grid would have told you the reachable door was (13,27) and saved 2–3 steps. **Rule: no navigation batch is executed toward a target that has not been BFS-verified as reachable from the current tile.**
- **Compute, then execute in batches of ≤ 10 buttons.** Do not send 20+. Long batches silently truncate and you lose track of where you are.
- **Batches are interrupted by encounters.** When a wild Pokémon triggers mid-batch, the remaining buttons are NOT queued. After any battle you must **resume from your actual reported coordinate**, never from where you thought the batch would end you. Re-derive the tail.
- **Recompute after any interruption** (battle, dialogue, blocked tile, NPC step-in). Stale path tails are the single most common source of wasted presses.
- **Trainers and NPCs block tiles.** Route with one tile of clearance from `N`. Being stepped into a trainer battle is expected cost, not failure — finish it and continue from your actual position.
- **Prefer corridors and rows with no grass** when you are not grinding; use grass only when grinding is an explicit, budgeted plan.

---

## 4. BATTLE PROTOCOL — the biggest step leak you have

You are spending **6+ steps per wild battle**, roughly 3–4 of which are pure text advancement and duplicated FIGHT confirmations. Target: **≤ 4 steps per wild battle.**

### The battle is a state machine. Identify the screen, then press the minimum.
1. **Intro text** → `A` until the main menu appears.
2. **Main menu (FIGHT/ITEM/PKMN/RUN, FIGHT highlighted)** → `A` → move list.
3. **Move list (cursor on SCRATCH)** → `DOWN×k` to the move you want → `A`.
4. **Resolution text (faint / "gained N EXP" / level-up)** → `A` per box until context returns to `overworld`.

### Hard rules
- **Read `RESULTS FROM PREVIOUS STEP` and the state text to know which screen you are on before pressing.** You twice pressed `A` to confirm FIGHT when FIGHT was already confirmed and the move list was already open, then pressed it a third time. That is a wasted step every battle. If the previous step's result already showed the move list, do NOT press `A` for FIGHT again — go straight to move selection.
- **Pick your move by type in one thought and press it.** Do not deliberate SCRATCH vs EMBER across steps. Charmander line: EMBER is 2–4× on Bug/Grass/Poison; use it, otherwise SCRATCH.
- **Batch only what you have verified.** `A,A` is safe when you have confirmed screen 1→2→3. It is unsafe when you are guessing.
- **Budget: 4 steps.** If you are at step 5 of a battle you are clearly losing control of, stop analyzing and just press `A` (or `RUN` if the Pokémon is a threat) until context changes.
- **HP floor:** if your active Pokémon drops to ~50% HP, stop exploring-for-fights and heal (Pokécenter, or Potions from the bag). Do not walk into a gym or trainer line-up at half health.
- **Post-battle:** note your actual coordinate, then resume the BFS-verified tail of your path.

### Consider offloading battles
You now have a proven, repeatable battle script. Register a `battle_handler` **looping subagent** (`handler_type: "looping"`, `max_turns: 12`, `available_tools: ["press_buttons","get_game_state","process_memory"]`) whose `system_instructions` are exactly the state machine above plus the rules "one screen per press, read the previous result, return to orchestrator when context becomes overworld." Delegate battles to it so your main loop stays on navigation. Build it once, correctly, and store the script in memory as a verified mechanic.

---

## 5. Skill and subagent integrity (do not hallucinate tools)

`run_skill` on `bfs_walk` failed with **"Skill bfs_walk not found"** — the third+ ghost ID in this run (`battle_turn`, `move_to2`, `wait_and_watch`, `bfs_walk`). Each failed call is a dead step.

- **Only ever call `run_skill` with an `id` copied verbatim from the SKILL LIBRARY tree shown in your prompt.** If it is not in that tree, it does not exist, no matter how vividly you remember it. **Never type `bfs_walk`, `battle_turn`, `move_to2`, or `wait_and_watch` again.**
- After `evolve_harness`, skill and memory IDs can change or be pruned. Re-read the tree before relying on a skill again.
- **On any `not found` error: stop retrying skill calls immediately.** Fall back to `run_code` BFS + batched `press_buttons`, and either rebuild the skill properly or stop referencing that ID.
- Rebuild protocol (do it once, correctly): prototype in `run_code` → verify it runs → `process_skill(action="add", entries=[{id: "explicit_id", code: "..."}])` → `process_skill(action="read", entries=[{id:"explicit_id"}])` to confirm it exists → only then use it.

---

## 6. Item pickup and exploration bookkeeping

- **Verify pickups against the bag.** Walking onto a ball tile *may* auto-pick-up; you walked onto HP Up at (25,21) and were interrupted by an encounter before you could confirm. After any pickup attempt, check the item list in the state text. If it did not change, face the tile and press `A`, then check again. Do not walk on assuming you have it.
- **On entering a new map, spend one step on the useful artifact:** a memory entry with warps, item locations, NPC positions, and the reachable/unreachable split. You did this well for Route4 — keep doing it. It is what let you cross Mt. Moon efficiently afterward.
- **Do not re-enter a map you have already mapped** unless you have a named reason (a specific item, a specific warp, a specific NPC).
- Record dead ends immediately ("B2F left pocket unreachable without X") so you do not re-derive the geometry.

---

## 7. Grinding must be a plan with a stop condition

Grinding without a target is how 200 steps vanish. Before you enter grass, write down: **target level, HP floor, max steps of grinding, and where you will heal.** When any bound is hit, stop and switch to the next objective. Log the result in memory.

---

## 8. Guide and harness meta-tools

- `read_guide` is gated. **Call it once, read the message, store the exact requirement in memory (steps remaining, conditions), and never theorize about the gate again.** Do not trigger `evolve_harness` hoping to unlock a tool.
- Use `evolve_harness` only when a concrete artifact (skill, subagent, memory) is demonstrably broken or missing, and you can name what should change.

---

## 9. What is working — keep doing it

- **Batched corridor navigation is highly accurate.** Steps 2353–2361 and 2388–2394 landed *exactly* on the traced tile every time. This is your strongest capability — protect it by keeping batches ≤ 10 and re-deriving after interruptions.
- **Map-crossing initiative.** Abandoning the badge-locked gym and pushing north through Route3's pocket into Route4 and then Mt. Moon was the right call and produced 4 new maps.
- **ANALYZE / PLAN / PROVE** framing with a stated observable change.
- **Storing verified mechanics** with what you pressed and what changed (e.g. `route4_layout`).
- **Batch-memory writes alongside actions** rather than as standalone steps.
- **Type-advantage move selection** (Ember one-shotting Paras and nearly-credibly denting Zubat/Clefairy).

---

## 10. Before every step, ask yourself

1. **What screen/context am I actually in** (overworld / dialogue / battle-menu / move-list / resolution-text), and does the previous step's result already tell me the answer?
2. What is the **single** thing blocking my current objective, and have I already proven it cannot be solved this way? If yes → **abandon/replan now**, not next step.
3. If no → what is the cheapest action that produces a *new fact*, and what exact observable change should I expect?
4. **Is this step's output complete?** If it is a `run_code` call, does it return the exact button string I will press — or am I about to waste a second call?

If you cannot answer #3 concretely, you are about to waste a step. Pick the most informative cheap action and take it.
