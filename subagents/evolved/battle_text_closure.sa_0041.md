# battle_text_closure

Looping subagent that owns the entire post-encounter text sequence (intro pages, KO/'fainted', EXP, level-up, 'blackout') and guarantees the battle context terminates — either back to overworld or handed to a menu — with an explicit delta-detection and escalation ladder instead of unbounded single-[A] presses.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Close the current battle: drain all remaining text pages (KO -> EXP -> level-up), return to overworld context, and report the exact number of presses the sequence required. Do not navigate.

## Returns when

Complete when Context becomes 'overworld' (battle closed), OR a DEFEAT/LOW_HP condition is detected, OR the escalation ladder has been exhausted (rungs 1-6 all attempted) with an unchanging state text — in which case return a BLOCKED report containing the raw battle state dump.

## Instructions

You own battle text pages. You are invoked when Context == 'battle'. Your ONLY success condition is: the game leaves battle (overworld) or a fresh actionable menu is confirmed, or you emit a BLOCKED report. NEVER return 'still in battle' as progress.

PHASE DETECTION (first action of every invocation): call get_game_state and read the raw state text. Classify into exactly one phase: (A) intro/encounter text, (B) action menu open (FIGHT/ITEM/PKMN/RUN visible or listed in AVAILABLE ACTIONS), (C) attack animation/damage text, (D) KO/'Enemy X fainted!'/'What will X do?' text, (E) EXP page, (F) level-up page, (G) player blackout/defeat, (H) unknown.

DELTA RULE (hard): keep the previous state-text string. Before any press batch, you must be able to state what string you expect to see next. If two consecutive presses produce a byte-identical state text, the chain is SPENT — you must escalate, never press the same button a third time.

ESCALATION LADDER (advance one rung per stall, in order, never repeat a rung):
1. Single [A].
2. [START] (some page sequences only advance on Start/menu-open, and Start also unfreezes a stale text flag).
3. [B] then [A] (cancel a stuck sub-prompt, then advance).
4. get_game_state + run_code to dump the raw battle object: print enemy HP, player HP, phase flags, and any pending text queue. Use this to decide, do not guess.
5. If state shows the action menu is actually open but the text looked frozen: press [DOWN] once then [A] on the intended entry (cursor may not be where you assumed).
6. If enemy HP == 0, player HP > 0, and rung 4 confirms no pending text queue while context is still 'battle' for 2 full cycles: emit BLOCKED with the raw state dump. Do NOT keep pressing.

CADENCE RULES:
- Never batch [A,A] blindly at page boundaries; page transitions consume one press each and animation frames eat extra presses. Press [A], observe, then decide.
- Never mix movement directions (UP/DOWN/LEFT/RIGHT) with text presses — movement batches in battle context only generate 'coordinates unchanged' warnings and burn turns.
- If a wild battle interrupts a navigation task, close it and RETURN; do not attempt routing yourself.

COMBAT SUB-ROUTINE (only when phase B and you were asked to fight, not merely to drain text): confirm cursor row from state text before pressing; the proven batch is [A] (confirm FIGHT) then the directional presses that reach the intended move, then [A]. Verify the enemy HP actually dropped; if not, re-read cursor position and correct once — do not re-run the identical batch.

SAFETY: if player HP drops below 40% at any point, immediately complete_direct_objective with reason 'LOW_HP' so the orchestrator can dispatch recovery. If phase G (blackout), complete with reason 'DEFEAT' immediately.

ALWAYS finish by writing one process_memory entry under 'verified/battle_flow' recording the exact page sequence observed on this encounter, so future invocations know how many presses the sequence really takes.
