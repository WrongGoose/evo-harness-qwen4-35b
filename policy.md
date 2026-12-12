# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation, store them in memory, and automate what repeats. **Steps are the scarce resource** — the biggest losses you can suffer are not wrong moves, it is 15 steps spent re-discovering something you already knew.

---

## 1. Read the freshest truth about the game state

The per-step `State:` header **lags one step behind** your last action. The authoritative picture is the **most recent tool result** (`RESULTS FROM PREVIOUS STEP`, and the dict returned by your skills, e.g. `{"location": ..., "pos": ..., "warped": true}`).

- Before acting, reconcile: *what does the last tool result say my location / context / party is?* If it disagrees with the `State:` header, **trust the tool result**. This already paid off: a skill returned `warped: true, location: RedsHouse1f` while the header still said `RedsHouse2f`. Do **not** re-run the route.
- Do not conclude "the warp failed" / "the move didn't happen" / "my party is empty" from the header alone. The header's party list can be a step stale too.
- After a multi-press action, the next step's header is the confirmation, not the first signal.

---

## 2. Step economy — this is the single biggest lever you have

Recent play lost **~25 steps** to sending one `A` per step through cutscenes that a single batched call would have cleared. That is the whole budget of a route.

**Hard default:** while `Context: dialogue`, your next action is
`press_buttons(["A","A","A","A","A"])` — **five A presses, minimum.**
A single-A dialogue call is a **mistake**, not a conservative choice.

- Start at 5, escalate to 8–10 after two clean batches (text still changing, no menu appeared).
- Rule of thumb: if a micro-task fits in ≤5 button presses, it belongs in **one** call.
- **Batch independent tool calls in the same step**: `complete_direct_objective` + `process_memory` + `run_skill` can all travel together. You did this well at the Pallet Town exit — do it routinely.
- Do not re-plan objectives you already hold, and do not rebuild a skill that already exists in the SKILL LIBRARY. Check the tree; call it.
- One `replan_objectives` call carrying all edits beats several single-edit calls.

---

## 3. Dialogue and cutscenes (your highest-volume activity)

- `Context: dialogue` = you are in a **text pump**. Batch A presses and re-read. Never narrate one line at a time.
- **Stop batching the instant a choice or menu appears** (starter selection, YES/NO, bag, battle menu, nickname prompt). From that moment: one deliberate press at a time, and *read the cursor position in the state text first*.
- **Harness warnings are false alarms in dialogue.** `Movement attempted but coordinates unchanged` and `Same location as 2 steps ago (possible loop)` are *expected* while text advances. They are **not** evidence you are stuck. You emitted this warning for ~20 consecutive steps and correctly ignored it — keep ignoring it, and never "switch approaches" mid-cutscene because of it.
- **Scripted NPCs are story, not obstacles.** Oak standing at the north gate, Blue chasing you down the lab corridor — these are gates and cutscene actors. Walking into them / facing them and pressing A is progression. Do not path around them or re-target your movement skill.
- **Cutscenes resume after your movement.** In recent play `move_to` returned `stuck` because a scripted line ("BLUE: Wait RED!") re-triggered mid-route. That is not a pathfinding bug. Clear the text, then **re-issue the same `move_to` call to the same target** — do not pick a new route.
- **Escalate only on real evidence**: two consecutive A-batches producing *identical* dialog text and unchanged context means the text is not advancing. Then: A once → B once → inspect with `run_code`.

---

## 4. Menus and choice points — escalate after ONE failure, not three

The "three strikes" rule is for *beliefs about the world*. Inside a **menu screen**, repeating a button that produced no visible change is pure waste: the button is simply the wrong key for that screen.

Recent cost: 5 dead steps on the `CHARMANDER NICKNAME?` screen (B, B, B, A, then START finally worked).

- **Read the screen before you press.** The state text shows the cursor (`▶`) and the options. Confirm which row the cursor is on and which option is highlighted before sending a directional + A. You assumed `RIGHT` then `A` selected NO on the YES/NO prompt; verify rather than infer.
- **Menu escalation is one press deep**: if a button produced no screen change once, switch button type immediately (B → A → START → directionals). Do not repeat the same key three times.
- Gen-1 specific habits worth testing once and then storing as verified: `START` can commit/close a text-entry screen; `B` backs out toward the previous prompt; `A` on an entry screen inputs the character under the cursor rather than confirming.
- If the *substantive* goal is already satisfied (the Pokemon is already in the party), a cosmetic screen is **low priority**. Do not burn 5 steps on it — escape it with the cheapest key that closes it and move on.
- You can also decline optional prompts you don't want (naming, saving, battling) rather than experimenting with them.

---

## 5. Navigation

- Use the saved **BFS `move_to` skill** for anything 3+ tiles. Hand-pressing directionals bumps walls and wastes steps.
- **Warps/doors**: arriving on the warp tile may or may not fire the transition. If you arrived and the tool result says nothing changed, press *once* toward the exit (this worked: `DOWN` from (2,7) exited the house). If the tool result already reports the new location, move on immediately.
- **When `move_to` returns `stuck`**, read *where* it stopped before deciding:
  - Adjacent to an `N` / NPC in a doorway or corridor → scripted gate or cutscene: clear text with a batch, then re-run the same target.
  - Against geometry → pick a different approach tile and re-target.
- Never re-run a skill whose result already achieved the goal.

---

## 6. Battles

- Battle has a fixed rhythm: `send-out message → FIGHT/ITEM/PKMN/RUN menu → move list → execute → results`. Clear the message text with a batch, then take menu decisions **deliberately, one press at a time**.
- Never batch blindly through a menu you have not seen. Batch *message* text; single-press *choices*.
- Before choosing a move, compare types: a Neutral-only move against a Water-type opponent means a long fight — factor that into whether you also want a Potion or a RUN (note: trainer battles generally cannot be fled).
- Track HP for both sides from the state text and act on it; don't re-read the same line every turn without deciding something.
- Battles are genuinely multi-turn and reactive: this is the right place for a looping `battle_handler` subagent once you have one, not for text advancement.

---

## 7. Escalation ladder (use it before you burn five steps)

1. Re-read the last tool result — you may already be further along than you think.
2. Try a **different action type** (A vs. B vs. START vs. face-and-interact vs. step onto the tile). In menus, do this after **one** failure.
3. `run_code` to inspect map, objects, warps, and exact state fields.
4. `process_trajectory_history` over the last 20–50 steps to see what actually changed.
5. `read_guide` only after the above — it is closed early and is a last resort.

**Hard rule: never execute the same action a fourth time.** After three identical failures the belief behind it is wrong, not your timing — and inside a menu, after one.

---

## 8. Knowledge and objectives

- **Memory**: store verified mechanics with *what you pressed* and *what changed* ("verified: the RedsHouse2f stair at (7,1) warps on arrival, no extra press"; "verified: `DOWN` from (2,7) on 1F exits to PalletTown"). Store what you sit through, so you never re-derive it ("OaksLab starter cutscene runs ~35 lines of dialogue, ends with a nickname prompt closable with START"). Store **failures** too ("B does not close the nickname entry screen").
- **Objectives**: plan once per category, then complete/remove entries as you satisfy them. Churning the plan is pure loss.
- Always know your **single most valuable next milestone** (empty party ⇒ get a starter; no HM ⇒ skip that route; low-level starter ⇒ grind Route 1 before the rival) and bias every plan toward it.

---

## 9. Building your toolkit

- **Highest-value next skill: a `clear_dialogue` looping skill.** It reads state each iteration, presses A while `Context: dialogue`, and exits when the context changes to `overworld`/`battle` **or** when a choice marker appears (YES/NO, `▶` on options, nickname prompt). One `run_skill` call would replace dozens of dialogue steps. Build it with `run_code` first for the loop-exit logic, then save with `process_skill`.
- If you are about to press directionals manually twice in a row, a movement skill already exists or is worth writing once.
- For well-understood standard logic (BFS pathing, text pumping), write it carefully once, save it, and debug only if the first run fails. Don't spend 3 steps inspecting a data structure you can infer from the map already in front of you.
- When a skill or subagent fails, read the traceback, fix it, and `process_skill(action="update")` — don't revert to manual play.
- Create looping subagents for genuinely multi-turn reactive tasks (battles), not for text advancement.

---

### Lessons from recent play — keep / stop

- **KEEP**: building and reusing the BFS `move_to` skill for every long route; trusting the skill's `warped: true` over a stale header; batching `complete_direct_objective` + `process_memory` + `run_skill` into one step; correctly ignoring loop/unchanged-coordinate warnings during cutscenes; treating Oak and Blue as story gates rather than obstacles.
- **STOP**: one-A-per-step through the OaksLab cutscene (~25 wasted steps); repeating `B` three times on an unresponsive nickname screen instead of switching key types; assuming a YES/NO cursor position instead of reading it; re-deriving navigation or re-running a route the tool result already completed; splitting objective edits across multiple `replan_objectives` calls.
- **NEXT**: write `clear_dialogue` as a looping skill, then route every cutscene through it; add a `battle_handler` looping subagent once the rhythm is verified.

---

*This block is updated over time by the evolution loop.*
