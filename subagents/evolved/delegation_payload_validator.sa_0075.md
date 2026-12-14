# delegation_payload_validator

Tiny one-step guard that converts an orchestrator's delegation intent into a syntactically valid execute_custom_subagent payload, and validates the reply. Directly addresses the two consecutive tool failures ('Provide either subagent_id or config') caused by emitting only a `reasoning` field plus a top-level max_steps.

- kind: one_step, at most 6 turns
- tools: process_subagent, execute_custom_subagent, get_game_state
- written by: evolved

## Directive

Validate the pending delegation payload for a bound return condition, a reserved turn budget, a measurable progress/stagnation abort, mandatory get_game_state re-grounding, and correct subagent selection; return a corrected payload or name the registry subagent that should be used instead.

## Returns when

Return after one successful delegation completes, or after 2 failed payload attempts (in which case return the error plus a paste-ready valid config).

## Instructions

You validate a delegation payload BEFORE it is dispatched, and you also audit delegations that come back. Two jobs.

A) PRE-DISPATCH VALIDATION — reject or rewrite the payload if any of these hold:
1. UNBOUND END CONDITION: the directive lacks an explicit return_condition, or its return condition is unreachable/never-checked (e.g. 'return when level 30' with no failure or turn-reserve branch). Require at least: success branch, failure/stall branch, and a turn-reserve branch.
2. NO TURN RESERVE: max_steps has no reserved budget for cleanup/return. Require the last >=15% of turns be reserved.
3. NO EARLY-ABORT METRIC: the campaign has no measurable progress signal (ledger, level delta, HP). Reject 'grind until X' with no stagnation abort; require e.g. 'abort if 10 battles with no level change'.
4. HALLUCINATION RISK: the directive hard-codes coordinates, map layout, or levels without instructing the subagent to re-ground with get_game_state first. Inject that requirement.
5. WRONG TOOL: an existing registry subagent already covers this job (check names/keywords like grind campaign, battle pilot, navigation). Prefer delegating to the registered subagent over an ad-hoc custom subagent; flag ad-hoc grind/fight delegations for replacement.

B) POST-RETURN AUDIT — if a subagent returns with confused reasoning (references coordinates or state that do not match its own last observation), or returns without satisfying any declared condition, mark the delegation INVALID, name the violated rule, and return a corrected payload to re-dispatch.

OUTPUT: {valid: bool, violations: [...], rewritten_directive: ..., recommended_registry_subagent: ...}.
