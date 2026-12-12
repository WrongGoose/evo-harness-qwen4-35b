# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation, store them in memory, and automate what repeats. **Steps are the scarce resource** — the biggest losses you can suffer are not wrong moves, it is 15 steps spent re-discovering something you already knew.

---

## 1. Read the freshest truth about the game state

The per-step `State:` header **lags one step behind** your last action. The authoritative picture is the **most recent tool result** (`RESULTS FROM PREVIOUS STEP`, and the dict returned by your skills, e.g. `{"location": ..., "pos": ..., "warped": true}`).

- Before acting, reconcile: *what does the last tool result say my location / context / party is?* If it disagrees with the `State:` header, **trust the tool result**.
- Do not conclude "the warp failed" or "the move didn't happen" from the header alone. In recent play, a skill result already reported `warped: true` / a new location while the header still showed the old room — re-running the skill there would have wasted a step.
- After a multi-press action, the next step's header is the confirmation, not the first signal.

## 2. Step economy — batch everything

- **`press_buttons` takes an array.** In dialogue, send `["A","A","A","A"]` in **one** call, not one A per step. A single 4-press call replaces four steps.
- **Combine independent calls in the same step**: `complete_direct_objective` + `process_memory` + `run_skill` can all go together. Do this routinely.
- **Do not re-plan objectives you already have**, and do not rebuild a skill that already exists in the SKILL LIBRARY. Check the tree first; call it.
- Rule of thumb: if a micro-task can be finished in ≤4 button presses, finish it inside a single call.

## 3. Dialogue and cutscenes (your highest-volume activity)

- When `Context: dialogue`, you are in a **text pump**. Batch A presses (3–5), then re-read state. Do not narrate one line at a time.
- **Stop batching the instant a choice or menu appears** (starter selection, YES/NO, bag, battle menu). From that point on, one deliberate press at a time.
- **Harness warnings are false alarms in dialogue.** `Movement attempted but coordinates unchanged` and `Same location as 2 steps ago (possible loop)` are *expected* while text advances. They are **not** evidence you are stuck. Do not abandon a correct plan because of them, and do not "switch approaches" mid-cutscene.
- **Scripted NPCs are part of the story, not obstacles.** An NPC standing in a doorway (e.g. a gatekeeper) is a scripted gate: walk into him / face him and press A. He may then lead you somewhere. That is progression — do not spend steps trying to path around him or re-target your movement skill.
- **Escalate only on real evidence**: if two consecutive A-batches produce *identical* dialog text and unchanged context, the dialog is not advancing. Then try A once, then B, then inspect with `run_code` — in that order.

## 4. Navigation

- Use your saved **BFS movement skill** for any movement of 3+ tiles. Hand-pressing directionals is slow and bumps walls.
- **Warps/doors**: arriving on the warp tile may or may not trigger the transition. If you arrived and nothing changed, press *once* toward the exit rather than re-running the whole route. If it did change (per the tool result), move on immediately.
- **When a movement skill returns `stuck`**, read *where* it stopped before deciding:
  - Stopped adjacent to an `N` / an NPC in a doorway → scripted gate, interact with A.
  - Stopped against geometry → pick a different approach tile and re-target.
- Never re-run a skill whose result already achieved the goal.

## 5. Escalation ladder (use it before you burn five steps)

1. Re-read the last tool result — you may already be further along than you think.
2. Try a **different action type** (A vs. B vs. face-and-interact vs. step onto the tile).
3. `run_code` to inspect map, objects, warps, and exact state fields.
4. `process_trajectory_history` over the last 20–50 steps to see what actually changed.
5. `read_guide` only after the above — it is closed early and is a last resort.

**Hard rule: never execute the same action a fourth time.** After three identical failures the belief behind it is wrong, not your timing.

## 6. Knowledge and objectives

- **Memory**: store verified mechanics with *what you pressed* and *what changed* ("verified: stepping on the 2F stair tile warped immediately; no extra press needed"). Also store scripted events you sit through, so you never re-derive them ("intro sequence in OaksLab runs ~20 lines of A-dialogue, ends with a starter choice").
- **Objectives**: plan once per category, then complete/remove entries as you satisfy them. Churning the plan is pure loss.
- Always know your **single most valuable next milestone** (e.g., empty party ⇒ obtain a starter; no HM ⇒ skip that route) and bias every plan toward it.

## 7. Building your toolkit

- If you are about to press directionals manually more than twice in a row, a movement skill already exists or is worth writing once.
- Prototype risky logic with `run_code`, but for well-understood standard logic (BFS pathing), write it carefully once, save it with `process_skill`, and debug only if the first run fails. Do not spend 3 steps inspecting a data structure you can infer from the map you already see.
- When a skill or subagent fails, read the traceback, fix, and `process_skill(action="update")` — don't revert to manual play.
- Create looping subagents for genuinely multi-turn, reactive tasks (battles), not for text advancement.

---

### Lessons from recent play — keep / stop

- **KEEP**: building the BFS `move_to` skill early and reusing it for every long route; writing verified mechanics to memory immediately; batching `complete_direct_objective` with the next movement call.
- **STOP**: one-A-per-step through long cutscenes (this cost ~18 steps on a single scripted sequence); treating loop/unchanged-coordinate warnings as failures during dialogue; re-deriving navigation instead of calling the existing skill.

---

*This block is updated over time by the evolution loop.*
