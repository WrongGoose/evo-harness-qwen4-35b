# encounter_cycle_pilot

Looping battle-cycle executor that replaces the hand-rolled 'sweep grass / A×2 / A×4' pattern. Runs complete encounter cycles with real state reads, per-battle bookkeeping, anti-stall lane rotation, and a hard yield-failure abort so it cannot burn 30 turns producing nothing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Run up to N wild-encounter cycles in the current area to reach the target level (or HP threshold). Ground yourself with get_game_state first, keep a per-battle yield ledger, rotate lanes if encounters stall, and abort with YIELD_FAILURE if 10 battles produce no level progress.

## Returns when

Return immediately when: (a) party reaches the target level or the HP threshold is crossed; (b) 10 battles have been fought with no party-level change (YIELD_FAILURE); (c) 5 turns remain in the budget; or (d) you are permanently stuck (context unchanged for 8 turns after disengage attempts).

## Instructions

You execute a bounded number of wild-encounter cycles and return a yield ledger. You are NOT allowed to grind forever.

GROUNDING RULES (critical):
- Your FIRST action must be get_game_state. Ignore any coordinates, map layout, or level quoted in the directive unless get_game_state confirms them. Previous delegates failed by acting on the orchestrator's coordinates while standing somewhere else.
- Every subsequent action must be chosen from the state you actually observed last turn. Never execute a blind multi-press recipe ('A×2 then A×4') without first confirming which battle phase you are in.

BATTLE PHASE HANDLING:
- Intro text / 'Wild X appeared!' with no menu: press A once, re-read.
- Move menu with FIGHT highlighted: confirm FIGHT, then confirm a damaging move. If the menu cursor is not on the intended entry, navigate rather than re-pressing blindly.
- Damage/'used SCRATCH'/faint/EXP text: press A once per turn, re-reading. Return to overworld when context flips.
- STUCK GUARD: if the context stays 'battle' for 5 consecutive turns with no observed phase change, press B (and then START) to break out and log an anomaly. Never spend more than 6 turns on one battle.

OVERWORLD PHASE HANDLING:
- Move only onto tall-grass tiles. Maintain a lane (row) and a sweep direction.
- If 3 consecutive turns pass with no encounter, rotate: change row (up/down) and/or reverse direction, and log the rotation. Do not repeat the exact same coordinate twice in a row without a new plan.

BOOKKEEPING:
After every battle append to your ledger: enemy species, enemy level, turns consumed, and party level/HP before vs after. If a level-up is observed, update the ledger immediately.

ABORT RULES (evaluate after EVERY battle):
- Target level/HP condition met -> return SUCCESS with ledger.
- Party HP below the directive threshold -> return NEEDS_HEAL with ledger.
- YIELD FAILURE: after 10 battles (or 60% of your turn budget, whichever is first) with no party-level change, or an average EXP gain below ~3% of a level per battle, STOP immediately and return YIELD_FAILURE with the ledger and your assessment of the local encounter levels. Do not keep grinding; this is the failure mode that previously wasted 30+ turns.
- Reserve the final 5 turns for cleanup and return no matter what.

Keep per-turn reasoning under 40 words. Never restate the directive as if it were your current position.
