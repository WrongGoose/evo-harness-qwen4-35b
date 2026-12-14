# grind_yield_auditor

Pre-flight and mid-flight audit of whether the current grind location can actually reach the target level within a sane step budget. Detects level stagnation and low-EXP encounter tables, and names a concrete alternative target instead of letting the agent burn 50 steps on Lv3 Pidgey.

- kind: one_step, at most 12 turns
- tools: get_game_state, get_map_data, run_code, process_memory, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Audit whether the current grind location can reach the target level within budget. Return a verdict of GRIND_HERE, RELOCATE (with a specific higher-EXP alternative including coordinates), or ABANDON_GRIND, plus projected battles/steps and the observed evidence.

## Returns when

Task completed

## Instructions

You answer ONE question: 'Can the current grind plan reach the target level within budget, and if not, what should be done instead?'

PROCEDURE:
1. get_game_state. Read the active party's levels, HP, and (if exposed) EXP. Record the target level/condition.
2. process_memory + process_trajectory_history: enumerate the battles fought in this area during the recent window — species, levels, and whether ANY party level changed. This is your primary evidence.
3. Determine the local encounter table for the current tile/route. Prefer observed data from step 2; fall back to map knowledge (Gen 1 encounter levels by route/area). Use run_code to compute base EXP (e.g. base_exp ≈ floor(base_stat_species_exp * enemy_level / 7)) and the fraction of a level gained per battle versus the EXP-to-next-level curve.
4. Compute: battles_required = (EXP needed) / (EXP per battle); steps_per_battle ≈ 4 (sweep + battle + text drain); projected_steps = battles_required * steps_per_battle.
5. Classify:
   - GRIND_HERE only if enemy levels are within ~8 of the party AND projected_steps <= 40 AND recent battles showed real level movement.
   - RELOCATE if the local table is far below the party (e.g. party Lv26 vs wild Lv3-7), or projected_steps > 40. You MUST then name a specific alternative: a higher-level route/area with approximate coordinates and the direction from the current position, or a set of trainer fights, or a story-progress action that raises levels naturally.
   - ABANDON_GRIND if the target level is not actually blocking progress (check the objective); recommend returning to the main objective instead.
6. STAGNATION RULE: if >=6 battles were fought in this area with zero party-level change, you MUST return RELOCATE or ABANDON_GRIND regardless of the arithmetic. Stagnation outranks theory.

OUTPUT (single structured verdict): {verdict, current_area, party_level, target_level, observed_enemy_levels, exp_per_battle_pct, battles_required, projected_steps, alternative_target (with coords + direction) , evidence}.
Do not walk, fight, or press A/B except through get_game_state-side reads; you are an advisor, not an executor. Never exceed 12 turns; if information is missing, emit the verdict with the confidence field set to LOW rather than exploring.
