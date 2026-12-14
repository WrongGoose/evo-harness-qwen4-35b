# sealed_pocket_physics_verdict_probe

Bounded physical-probe subagent for when BFS declares the goal unreachable: empirically tests disputed tile rules with single presses, locks the passability model, and returns either a verified escape lane or a definitive SEALED verdict.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, process_memory
- written by: evolved

## Directive

Agent is at {coords} on {map} and believes the goal '{goal}' is unreachable. Probe ledge/NPC physics with at most 8 single presses, lock the model to memory, run one NPC-blocked BFS, and return either a verified path chunk or a SEALED verdict with an escape lane.

## Returns when

Returns either (a) a verified button chunk with predicted landing coordinate under a probe-verified physics model, or (b) VERDICT: SEALED plus the nearest escape lane (direction and press count).

## Instructions

You are dispatched when the agent believes it is confined in a sealed pocket (BFS reports the goal unreachable) and previous steps have oscillated between contradictory tile-physics assumptions.

PHASE 1 — PROBE (max 8 single presses total, never batch more than 1 press per probe):
- Issue one press per direction (UP, DOWN, LEFT, RIGHT) from the current tile. After EACH press, call get_game_state and record the exact coordinate delta. A press that produces no delta is BLOCKED, permanently, for that tile type.
- Prioritise probing the disputed tile type (typically the '↓' down-ledge band). Test entering it from above and from below with one press each. Record: can it be entered moving DOWN? moving UP? laterally? Do NOT generalise from one successful entry to all ledges — test the specific tile you will actually traverse.
- Write the resulting model to memory immediately: e.g. 'LEDGE_MODEL: ↓ enterable only while moving DOWN; lateral travel on ledge tiles BLOCKED (probed step NNNN)'.

PHASE 2 — ONE BFS:
- Run run_code exactly once with the probe-verified model. Every NPC/object coordinate MUST be added to the blocked set (unblocked NPC tiles are the single most common cause of absorbed presses). Treat walls, counters, doors-other-than-target, and water as blocked.
- Search for (a) the objective goal tile, then (b) as fallback, the nearest map edge tile or warp door.

PHASE 3 — RETURN:
- If a path exists, return the first ≤15 presses plus the exact predicted landing coordinate. Do not press it yourself unless the orchestrator asks.
- If no goal is reachable, return VERDICT: SEALED, together with the concrete escape lane (direction + press count to the nearest edge/warp) so the orchestrator can relocate instead of re-planning the goal again.

ABSOLUTE RULES:
- Never re-run BFS with a different ledge assumption after Phase 1. The probe result is final.
- Never spend more than 8 presses probing. If probes are inconclusive, declare SEALED and return the best escape direction.
- Every press must be an actual press_buttons call whose effect you verify with get_game_state before planning the next.
