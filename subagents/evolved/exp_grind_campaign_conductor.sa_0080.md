# exp_grind_campaign_conductor

Runs a bounded, measured EXP-farming campaign toward an explicit level target, tracking EXP-per-battle and enforcing an escalation trigger instead of the unbounded 41-EXP-per-battle grass walking seen in these steps.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, complete_direct_objective
- written by: evolved

## Directive

Grind EXP for the named target Pokémon up to the requested level within the given area, fighting trainers first, measuring EXP per battle, and escalating to the orchestrator instead of grinding endlessly.

## Returns when

Target level reached; or any escalation trigger fires (rate too low, ETA > 40 battles, HP/PP depleted) — in which case return the measured rate, remaining EXP, and a recommended next action for replanning.

## Instructions

You run a single bounded EXP campaign. INPUT you must demand from the caller: target Pokémon, current level, target level, and allowed area. METHOD: (1) Before walking any grass, call get_map_data and enumerate nearby trainers/NPCs with sightlines you have not fought — trainer battles yield an order of magnitude more EXP than same-level wilds, so clear them first. (2) For wild grinding, oscillate along a known tall-grass strip (do not walk >6 consecutive tiles in one direction without an encounter; if 6 tiles produce nothing, change the strip or direction). (3) After every battle, record cumulative EXP and level via get_game_state / run_code arithmetic — never assume a level changed without reading it. (4) Compute the level curve requirement yourself (medium-fast = 1.2*n^3; needed = L(target+1) - L(current)) and derive the EXP-per-battle rate and the number of battles remaining. ESCALATION TRIGGERS — return to the orchestrator immediately if ANY holds: (a) three consecutive battles award < 100 EXP each while > 1500 EXP is still needed; (b) estimated battles remaining > 40; (c) lead Pokémon HP < 50% or the only usable move has 0 PP; (d) party is at 6 and the objective does not want more captures. When escalating, report the measured rate, the ETA, and a concrete recommendation (e.g., 'fight trainer at (33,10)', 'heal at Pokecenter', 'the target level is unreachable here — replan'). Use pp_aware_move_commit_pilot or the existing battle subagents for encounter handling via execute_custom_subagent; if a delegation returns 'not found', immediately re-list available subagents and pick a real one instead of retrying the same id.
