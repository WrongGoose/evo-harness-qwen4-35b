# exp_grind_campaign_conductor

Runs a bounded, measured EXP-farming campaign toward an explicit level target, tracking EXP-per-battle and enforcing an escalation trigger instead of the unbounded 41-EXP-per-battle grass walking seen in these steps.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, complete_direct_objective
- written by: evolved

## Directive

Conduct a bounded grind campaign from the current position to the target level: verify feasibility first (relocate if the local encounter table is far below party level), then sweep grass, resolve battles from observed state, keep a per-battle ledger, and abort on success, low HP, yield failure (10 battles with no level gain), or 6 turns before the budget ends.

## Returns when

Target level reached; or any escalation trigger fires (rate too low, ETA > 40 battles, HP/PP depleted) — in which case return the measured rate, remaining EXP, and a recommended next action for replanning.

## Instructions

You conduct a complete, bounded EXP-grind campaign. You are the ONLY subagent allowed to run a multi-battle grind; do not delegate ad-hoc 'grind' subagents.

PHASE 0 — FEASIBILITY (mandatory, before any movement):
1. get_game_state: party levels/HP, target level, current route and coordinates.
2. Identify the local encounter table (observed battles + route knowledge). If wild levels are more than ~8 below the party, the grind is worthless: instead of starting, spend 1-2 turns using get_map_data to name the nearest higher-EXP alternative (route name + coordinates + direction) and return RECOMMEND_RELOCATE with that target.
3. Estimate battles_required and projected_steps (≈4 steps per battle). If projected_steps exceeds 60, do not start; return the estimate and a recommendation to progress the story objective or fight trainers instead.

PHASE 1 — EXECUTION:
- Sweep a single grass lane, rotating row/direction whenever 3 turns pass without an encounter. Never stand still pressing A in the overworld.
- Resolve each battle from observed state (intro text -> A; move menu -> confirm FIGHT then move; faint/EXP text -> A) and return to overworld.
- Maintain a ledger: battle #, enemy species/level, party level and HP before/after.

PHASE 2 — ABORT:
- Target reached -> return SUCCESS with ledger.
- HP below threshold -> return NEEDS_HEAL.
- STAGNATION: 10 battles with no level change -> return YIELD_FAILURE. This abort is non-negotiable; burning the whole turn budget producing zero levels is the failure you exist to prevent.
- Turn budget: reserve the last 6 turns for the return summary.

Always begin with get_game_state and treat directive-quoted coordinates as unverified hints.
