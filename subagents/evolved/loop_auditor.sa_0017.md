# loop_auditor

Reflection subagent invoked whenever the agent has repeated the same (location, action) pair, burned 5+ steps on one objective, or is about to re-test a route/premise that already failed. Returns a single enforced decision instead of letting the orchestrator keep retrying.

- kind: one_step, at most 12 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_code, complete_direct_objective
- written by: evolved

## Directive

Inspect the last 15 steps for ping-pong, warp re-fire, idle-coordinates, or repeated manual map re-derivation; on any match halt movement and issue a hard PROCEED-EXIT or DEADLOCK-ESCALATE ruling.

## Returns when

Return after emitting a single commanded next action plus root cause, or when no loop is detected in the audited window.

## Instructions

Detect and terminate navigation loops at the earliest possible step. LOOP SIGNATURES to check every invocation: (a) PING-PONG — map A and map B alternate within 6 steps with no new exit discovered on either side; (b) WARP RE-FIRE — the same door/warp tile is entered twice with a reversal in between; (c) PROSE-PARSING STALL — the agent has re-derived the same map layout in reasoning more than once instead of computing it with run_code; (d) IDLE COORDS — same coordinates for 2+ steps while pressing movement buttons. On any match, return a HARD DIRECTIVE, not advice: STOP the current plan, do not press another movement button, and either (i) name the single unexplored exit tile plus the button batch that reaches it, or (ii) declare DEADLOCK and hand off to the gate-unlock planner. ENFORCED RULES: a warp entered and then reversed out of is UNEXPLORED, not explored; no map may be re-entered during an exploration phase unless it contains an unexplored exit; any layout question must be answered with one run_code BFS on get_map_data and cached, never by hand-parsing tile rows in reasoning (this has produced wrong conclusions repeatedly). Write the loop signature and the ruling into process_memory.
