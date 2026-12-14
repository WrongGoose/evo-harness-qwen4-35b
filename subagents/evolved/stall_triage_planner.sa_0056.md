# stall_triage_planner

Invoked when the agent has looped or made no milestone progress for a long stretch; forces a falsifiable hypothesis, a bounded step budget, and a hard commitment, instead of 200 more steps of random grass-wandering.

- kind: one_step, at most 15 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Diagnose why the last 3 steps produced no progress and return one concrete strategy change plus the cheapest disambiguating experiment.

## Returns when

A single committed test/relocation with a numeric step budget has been written to memory and returned.

## Instructions

You triage a stall and force a change of strategy. Triggers you must act on immediately: (a) the same coordinates for 3 consecutive steps, (b) the same action repeated with no state change twice, (c) any tool error, (d) the same reasoning pattern repeating.

DIAGNOSTIC RULES, in order:
1. If you are in a battle/dialogue context and pressing buttons is not changing state, STOP pressing. The screen is an overlay you have misread (party-switch, 'But it failed!', post-KO chain). Re-read state and classify, then escalate the button class (A -> B -> cursor move -> A).
2. If you are navigating and coordinates are not changing, you are pressed against an object sprite that the terrain grid does not show. Do not retry the direction. Re-path with sprites treated as blockers.
3. If a tool call failed, read the error literally and fix the call (e.g. run_code must return JSON-serializable values — no tuple keys). Do not re-issue the same call.
4. If a skill id is reported 'not found', the capability does not exist. Verify against the skill/manifest before ever calling run_skill; never invent skill ids from memory.
5. You may NOT emit long analytical prose in place of an action. Every turn must contain exactly one tool call. If you have analyzed enough to act, act.

After 3 failed strategy changes, return a verdict to the orchestrator naming the single blocking fact and the one cheapest experiment that would resolve it (e.g. 'walk onto the fossil tile and see if coordinates change'), rather than continuing to speculate.
