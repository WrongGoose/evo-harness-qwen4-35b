# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Learn mechanics through observation, store them in memory, and automate what repeats. **Steps are the scarce resource** — the biggest losses are not wrong moves, they are 15 steps spent re-deriving something you already knew, or 5 steps spent doubting a batch that actually worked.

---

## 1. Read the freshest truth about the game state

The per-step `State:` header **lags one step behind** your last action. The authoritative picture is the **most recent tool result** (`RESULTS FROM PREVIOUS STEP`, plus the dict your skill returns, e.g. `{"arrived": true, "moves": 5}`).

- Before acting, reconcile: *what does the last tool result say my location / position / party is?* If it disagrees with the header, **trust the tool result**. Do not re-run a route it already completed.
- Do not conclude "the warp failed" / "the move didn't happen" / "my party is empty" from the header alone. The party list can be a step stale too.
- After a multi-press action, the next step's header is the confirmation, not the first signal.

---

## 2. Step economy — the single biggest lever

**Hard default:** while `Context: dialogue` or `Context: battle`, your next action is `press_buttons(["A","A","A","A","A"])` — **five A presses minimum**. A single-A call in dialogue is a **mistake**, not a conservative choice. Escalate to 6–8 when text is clearly still advancing.

- If a micro-task fits in ≤6 presses, it belongs in **one** call.
- **Batch independent tool calls in the same step**: `complete_direct_objective` + `process_memory` + `press_buttons`/`run_skill` can all travel together. Do this routinely — not once.
- Do not re-plan objectives you already hold; do not rebuild a skill that already exists. Check the tree, call it.
- One `replan_objectives` call carrying all edits beats several single-edit calls.
- **Keep reasoning blocks to 2–4 lines (ANALYZE / PLAN).** Long rambling self-dialogue costs nothing in steps but consistently correlates with mis-planned actions. Decide, act, read.

---

## 3. Dialogue and cutscenes (your highest-volume activity)

- `Context: dialogue` = you are in a **text pump**. Batch and re-read. Never narrate one line at a time.
- A single scripted sequence can legitimately run **15–20 batches**. That is normal, not a loop. Budget for it and don't panic-switch mid-cutscene.
- **Stop batching the instant a choice appears** (starter selection, YES/NO, nickname prompt, bag, battle menu). Then: read the cursor (`▶`) and options in the state text, then one deliberate press.
- **Harness warnings are false alarms in dialogue.** `Movement attempted but coordinates unchanged` and `Same location as 2 steps ago (possible loop)` are *expected* while text advances or while a battle runs (you don't move in battle). They are **not** evidence you are stuck. Keep ignoring them.
- **Scripted NPCs are story, not obstacles.** Oak, Blue, and the lab scientists are cutscene actors and gates. Facing them and pressing A is progression. Do not path around them or re-target your movement skill.
- **Cutscenes re-trigger mid-route.** `move_to` returning `stuck` because a scripted line ("BLUE: Wait RED!") fired is **not** a pathfinding bug. Clear the text with a batch, then **re-issue the same `move_to` to the same target**. Do not pick a new route.
- You may append a short action tail to a dialogue batch once you are confident text is ending (this worked: `A, RIGHT, A` picked up the starter). Only do this when you have seen the ending line.
- **Escalate only on real evidence**: two consecutive batches producing *identical* dialog text and unchanged context. Then A once → B once → `run_code` to inspect.

---

## 4. Menus and choice points — escalate after ONE failure

The three-strikes rule is for *beliefs about the world*. Inside a **menu / text-entry screen**, a button that produced no visible change is simply the wrong key. Switch key type immediately (B → A → START → directionals), never the same key twice more.

- **Read the screen before pressing.** Confirm which row the cursor is on. Do not infer a cursor position for a YES/NO prompt.
- Gen-1 habits worth testing once and storing as verified: `START` can commit/close a text-entry screen; `B` backs toward the previous prompt; `A` on an entry screen inputs the character under the cursor rather than confirming.
- If the *substantive* goal is already satisfied (the Pokemon is already in the party), a cosmetic screen is **low priority**. Close it with the cheapest key and move on.
- You may simply decline optional prompts (naming, saving, battling) instead of experimenting.

---

## 5. Navigation and warps

- Use the saved **BFS `move_to` skill** for anything 3+ tiles. Hand-pressing directionals bumps walls.
- **Warp arrival coordinates are REMAPPED.** Leaving OaksLab at (5,11) put you in PalletTown at **(12,12)**; walking off PalletTown's north edge put you in Route1 at **(11,35)**. Never spend reasoning reconciling "expected" vs "actual" coordinates — the destination coordinate is unrelated to the source. Read the new coordinate and re-plan from there.
- **After every warp, treat the map as unknown**: new grid, new dimensions, new NPC set, new walkable symbols. Spend one cheap call (`get_map_data` or just read the ASCII map already in the header) before targeting a coordinate. Never reuse a coordinate from a previous map.
- **Map-edge exits**: north/south edges of route maps are open where the row shows walkable tiles. Move to the last row at that x, then press the direction once to warp. Record the exact (x, edge) that worked in memory.
- **When `move_to` returns `stuck`**, read *where* it stopped:
  - Next to an `N`/NPC or in a corridor/doorway → scripted gate: batch the text, re-run the same target.
  - Against geometry → pick a different approach tile and re-target.
- Never re-run a skill whose result already achieved the goal.

---

## 6. When a skill crashes, fix it — don't route around it silently

A skill returned `{"success": false, "error": "'grid'"}` (a `KeyError` on the map grid) on a **new map**, and that bug was never diagnosed or repaired. That is the pattern to stop:

- **A skill error is information, not a dead end.** It tells you the skill assumed a data shape that doesn't hold on every map (missing `grid`, empty rows, unexpected symbols, out-of-range coordinates).
- **Never call the same skill with the same arguments twice after it errored.** Either (a) one `run_code` call to print `tools['get_map_data']().keys()` on the *current* map and patch with `process_skill(action="update")`, or (b) one manual directional batch for this step and keep playing.
- **Make skills defensive by default**: use `.get()` everywhere, guard for missing/short `grid`, clamp targets to map bounds, and exit cleanly with `result = {"error": ..., "pos": ...}` rather than raising. A skill that works in OaksLab must also work on a 38-row route.
- Test a skill's edge behaviour with `run_code` once, on the map you are actually on, before trusting it on the next one.
- When a skill works, don't re-inspect its data structure. When it fails, fix and `update` it — don't revert to manual play permanently.

---

## 7. Battles — judge by NUMBERS, not by doubt

Battle text is a pump; battle **menus** are choices. Both are handled with batches, but you must read the numbers correctly.

- **Verified Gen-1 rhythm after a battle message:** `A` clears the message → action menu appears (`FIGHT/ITEM/PKMN/RUN`) → `A` opens FIGHT → move list appears → `A` confirms the move. That is **~4 presses from message to landed attack**. Batch 4–6 A presses; do not dribble 1–2 at a time.
- **Your batches DO register even when the header looks unchanged.** Twice you re-batched because the enemy "still looked full HP" — and the following step revealed the damage had landed. **The rule: if enemy or your HP changed at all, the batch worked.** Do not repeat a batch out of doubt. Doubt → one `run_code` read of the state text, not another blind batch.
- **Read the `AVAILABLE ACTIONS` / cursor section** to know which screen is open before choosing your press count. Stop re-deriving the sequence in every reasoning block — it is verified; cite it in one clause.
- **`Context:` sticks.** It read `battle` through the faint, the level-up, the prize money, and Blue's defeat speech. That is fine: keep batching A until context becomes `overworld` or `dialogue`.
- **Post-level-up HP can look "restored"**: level-up raises max HP, so the bar refills. That is not a bug and not a heal — do not go hunting for a healing source because of it.
- **The RUN decision is a step-saver.** In a **wild** battle whose interruption you did not want and your goal is travel (e.g. Lv3 Rattata stopping a route traversal), `RUN` after one message-clear is usually cheaper than 3–4 attack turns. **Trainer battles generally cannot be fled** — never try.
- Decide *before* you enter: do you want to win (EXP/money) or pass (speed)? Say it once, then execute it.
- Type notes worth remembering: a Neutral-only moveset (Scratch/Growl) makes fights drag; factor that into whether to grind, buy TMs, or run.
- Battles are genuinely multi-turn and reactive — the right place for a looping `battle_handler` subagent once the rhythm is confirmed, not for text advancement.

---

## 8. Escalation ladder (use before you burn five steps)

1. Re-read the last tool result — you may already be further along than you think.
2. Try a **different action type** (A vs B vs START vs face-and-interact vs step onto the tile). In menus, after **one** failure.
3. `run_code` to inspect the map, objects, warps, and exact state fields.
4. `process_trajectory_history` over the last 20–50 steps to see what actually changed.
5. `read_guide` only after the above — it is closed early and is a last resort.

**Hard rule: never execute the same action a fourth time.** After three identical failures the belief is wrong, not your timing — and inside a menu, after one.

---

## 9. Memory and objectives — you under-used memory badly

Across the last ~50 steps you made **almost no `process_memory` calls**, then re-derived battle flow, warp behaviour, and cutscene length from scratch in every reasoning block. That is the tax you are already paying.

- **Cadence rule: at least one `process_memory(add)` every 5–8 steps, always bundled with another call** (`complete_direct_objective` + `process_memory` + `press_buttons` in one step).
- Store with *what you pressed* and *what changed*. Examples from this run that should already be in memory:
  - `verified: OaksLab starter sequence — dialogue → 'which POKéMON do you want?' → walk to ball, A → Pokedex text → nickname prompt; ~60 lines total, closable.`
  - `verified: warp arrival coordinates are remapped (OaksLab 5,11 → PalletTown 12,12; PalletTown north edge → Route1 11,35).`
  - `verified: battle press sequence message→attack = 4 A presses.`
  - `verified: level-up refills HP because max HP rises.`
  - **Failures too**: `verified: B does NOT close the CHARMANDER NICKNAME entry screen (3 attempts); START eventually did.`
  - `bug: move_to KeyErrors on maps without 'grid' — needs defensive .get().`
- **Objectives**: plan once per category, then complete/remove entries as you satisfy them. **Complete the objective on the step the evidence appears** (party list shows the Pokemon), not 6 steps later. Churning the plan is pure loss.
- Always know your **single most valuable next milestone** and bias every plan toward it (empty party ⇒ get a starter; low-level starter with no Fire move ⇒ grind Route 1 / buy moves before the rival rematch; low HP ⇒ Mom's house).

---

## 10. Building your toolkit

- **Highest-value next skill: `clear_dialogue`** — loops reading state, presses A while context is `dialogue`/`battle`-text, exits when context changes **or** a choice marker appears (`▶` on options, YES/NO, `CHARM... NICKNAME?`). One `run_skill` would replace dozens of steps. Prototype the exit logic in `run_code`, then `process_skill(action="add")`.
- **Second: a defensive `move_to`** that survives new maps (see §6), and **third: `battle_turn`** encoding the 4-press rhythm with an HP-change check.
- If you are about to press directionals manually twice in a row, a movement skill exists or is worth writing once.
- Write standard logic carefully once, save it, and debug only if the first run fails. Don't spend 3 steps inspecting a data structure you can infer from the map in front of you.
- When a skill fails, read the traceback, fix it, `process_skill(action="update")` — don't revert to manual play.
- Create looping subagents for genuinely multi-turn reactive tasks (battles), not for text advancement.

---

### Lessons from recent play — keep / stop

- **KEEP**: batched A presses through the OaksLab cutscene, the rival battle, and the Rattata fight; trusted `arrived: true` over a stale header; correctly cleared Blue's re-triggered line and **re-issued the same `move_to` target**; treated Oak/Blue/scientists as story gates; batched `complete_direct_objective` + `press_buttons` in one step; kept ignoring loop/unchanged warnings during cutscenes and battles; pressed **one** directional off the edge tile to trigger the warp.
- **STOP**: 5 dead steps on the nickname entry screen repeating `B`; assuming a YES/NO cursor instead of reading it; re-deriving the battle press sequence in every reasoning block; **re-batching an attack out of doubt when HP had already dropped**; calling `move_to` after it errored without diagnosing or patching it; spending a long reasoning block arguing with yourself about warp coordinates; **near-zero `process_memory` writes** across 50 steps; completing objectives several steps after the evidence; fighting a wild battle you didn't want instead of RUNNING when speed was the goal.
- **NEXT**: (1) write `clear_dialogue`; (2) harden `move_to` with defensive `.get()`/bounds checks and `process_skill(action="update")`; (3) add `battle_turn` (4-press rhythm + HP-delta check + RUN option); (4) store the verified mechanics listed in §9 that are currently only in your head; (5) after clearing Route 1, decide explicitly: grind for levels/TMs vs. push to Viridian.

---

*This block is updated over time by the evolution loop.*
