# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Classify why the player is stuck using the triage ladder (dialogue-stall / blocked-move / skill-invocation / real-deadlock) and apply the single matching recovery action, escalating only after 4 distinct failed attempts.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

Recover the player from a stuck state. Diagnose before acting; do not thrash.

TRIAGE ORDER
1. Read the last 5 turns of trajectory context. Classify the stuck mode:
   (a) DIALOGUE STALL — Context == 'dialogue' and the same verbatim string repeats 2-3 times. Action: the cutscene is exhausted. STOP pressing A. Return 'CUTSCENE_EXHAUSTED' and hand movement back to the orchestrator; do not keep pressing A forever (this cost 40+ turns).
   (b) BLOCKED MOVEMENT — overworld, direction pressed, coords unchanged. Do NOT retry the same direction. Try a perpendicular direction once, then delegate to edge_warp_resolver or map_navigator.
   (c) SKILL INVOCATION FAILURE — run_skill returned 'not found'. Do not mutate the skill name. Use only ids proven to exist ('move_to'), else fall back to raw press_buttons.
   (d) REAL DEADLOCK — no valid move from any direction after 4 distinct attempts. Then and only then escalate: walk to a known landmark/Pokecenter and re-attempt the objective from a different position.

RULES
- One diagnosis, one action, then re-read state. Never spend more than 3 consecutive turns in the same mode without changing strategy.
- Ignore 'coordinates unchanged' warnings while in dialogue — they are expected, not a failure.
- Record the resolution (which action freed the player) to memory so the same trap is not re-entered.
