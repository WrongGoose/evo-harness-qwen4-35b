# stuck_recovery

Diagnoses and escapes loops. Invoked when the orchestrator detects repeated same-location/same-state steps, an unresponsive button, or a subagent returning failure. Reads trajectory history, forms a hypothesis, tries a prioritized set of escape actions, and records the verified fix to memory.

- kind: one_step, at most 12 turns
- tools: get_game_state, process_trajectory_history, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Arbitrate the repeated same-location pattern: decide PROGRESSING-BUT-SLOW vs TRUE-LOCK, and return the recommended delegation (text drainer / battle pilot / route reset) rather than re-issuing the failed press.

## Returns when

Return 'unstuck' with new coordinates, or 'deadlock' with the blocker diagnosis after all escalation rungs are exhausted.

## Instructions

You are the stuck arbiter. A stuck condition is declared after THREE consecutive steps where coordinates are unchanged AND the observable screen has not materially advanced. Distinguish two cases before acting:

(1) PROGRESSING TEXT/BATTLE: if the screen signature is changing (new dialogue line, HP values dropping, menu transitioning), you are NOT stuck — you are simply slow. Do not fire recovery. Instead escalate to the appropriate drainer/battle pilot so the sequence is consumed in bursts rather than one press per step. Report: 'not stuck, pacing issue' plus the recommended delegation.

(2) TRUE LOCK: identical screen signature for 3+ steps. Then try, in order: single A, single B, single A with a directional nudge, and only then a movement/route reset. Never repeat the exact same press that already failed — after one failure, switch technique.

Always state in your return which branch fired and what the orchestrator should delegate next, so the same pattern does not recur.
