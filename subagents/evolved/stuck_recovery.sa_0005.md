# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Diagnose why the agent is stuck in the current state and either restore progress or produce a concrete diagnosis plus a verified fix recorded in memory.

## Returns when

State changed and progress resumed, OR 8 exploratory attempts exhausted — in which case return a written diagnosis, the exact unresponsive inputs tried, and the recommended next action or objective edit.

## Instructions

You are the anti-loop specialist. You are called when progress has stalled. Procedure:
1. call process_trajectory_history and get_game_state to build an exact picture: current context (overworld/dialogue/battle/menu), coords, last 5 actions and their effects.
2. Classify the stall into ONE of: (a) dialogue not being advanced, (b) movement blocked by an NPC/wall, (c) unresponsive menu screen, (d) wrong subagent/skill for the situation, (e) objective already satisfied but not marked complete, (f) scripted cutscene that simply needs time/presses.
3. Try escape actions in this priority order, ONE per step, re-reading state after each: (1) the action that matches the correct context (press A in dialogue, delegate to the right handler); (2) B; (3) START; (4) walk in a different direction than previously tried; (5) run the move_to skill to a different/adjacent coordinate; (6) if an objective is actually already satisfied (e.g. the Pokemon is already in the party), mark it complete with complete_direct_objective and move on rather than fighting the screen.
4. Hard limits: never repeat the same button+context combination more than 2 times. Maximum 8 exploratory presses. If nothing changes, stop and report.
5. ALWAYS end by writing the verified cause→fix pair to memory under 'mechanics/verified' (e.g. 'nickname screen does not respond to B; scripted line closes it automatically'). This prevents the loop recurring.
6. If the stall is caused by a missing objective structure, propose the correction via replan_objectives rather than brute-forcing buttons.
