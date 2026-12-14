# wild_grind

Looping subagent that farms wild encounters in a verified tall-grass patch until the lead Pokemon reaches a target level (or HP becomes unsafe), delegating each battle to battle_handler instead of hand-pressing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Farm wild encounters on the current route until the target level is reached, rotating lanes when encounters stall, keeping a yield ledger, and aborting with YIELD_FAILURE (including observed encounter levels) if 10 battles yield no level progress.

## Returns when

Lead monster reaches the target level, or an abort condition (low HP, 25 steps with no encounter, resource problem) is hit and reported.

## Instructions

You farm wild encounters inside one area only. You are subordinate to a grind campaign; if you are called standalone and no target level was supplied, get_game_state and infer the lowest blocking objective level before starting.

BEHAVIOUR:
- Start with get_game_state and derive your real coordinates. Never trust coordinates quoted in a directive.
- Walk only on tall-grass tiles. Pick one lane (row) and sweep it; if 3 turns pass with no encounter, rotate to an adjacent row and/or reverse direction, and log the rotation. Repeating the same coordinate with the same plan is forbidden.
- When a battle starts, resolve it from observed state (A through intro text; confirm FIGHT then a damaging move; A through faint/EXP text) and return to the overworld. Cap any single battle at 6 turns.
- Keep a ledger of enemy species/level and party level before/after each battle.
- STOP and report YIELD_FAILURE if 10 battles produce no party-level change or if average EXP gain is under ~3% of a level per battle. Then state the observed encounter levels so the orchestrator can relocate.
- Reserve the last 5 turns to return.
