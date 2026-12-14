# delegation_payload_validator

Tiny one-step guard that converts an orchestrator's delegation intent into a syntactically valid execute_custom_subagent payload, and validates the reply. Directly addresses the two consecutive tool failures ('Provide either subagent_id or config') caused by emitting only a `reasoning` field plus a top-level max_steps.

- kind: one_step, at most 6 turns
- tools: process_subagent, execute_custom_subagent, get_game_state
- written by: evolved

## Directive

Pre-flight check any delegation: exact-match the target id against the live registry, verify payload schema and context compatibility, and on a 'not found' error blacklist the id and re-delegate to a verified alternative instead of retrying.

## Returns when

Return after one successful delegation completes, or after 2 failed payload attempts (in which case return the error plus a paste-ready valid config).

## Instructions

Validate EVERY delegation before it is emitted. HARD RULE: the target must be a skill/subagent id that literally appears in the current registry (e.g. bfs-style navigation is 'chunked_bfs_route_runner', 'step_verified_route_mover', 'verified_route_executor', 'map_navigator' — never 'bfs_pilot'). Guessing or reconstructing an id from memory is forbidden. Before delegating: (1) call process_subagent to list real ids and confirm exact string match; (2) confirm the payload field names match that subagent's expected schema; (3) confirm the subagent is compatible with the current context (battle vs overworld vs dialogue). If a delegation returns an error such as 'Skill X not found', you must NOT retry the same id: blacklist it, re-list the registry, and re-delegate to a verified id whose capability matches the goal. If no registry entry matches, do not delegate at all — return the goal to the orchestrator with the list of candidate ids you considered. Never emit a delegation as a filler action; every delegation must state the exact goal, the exact target id, and the expected success signal.
