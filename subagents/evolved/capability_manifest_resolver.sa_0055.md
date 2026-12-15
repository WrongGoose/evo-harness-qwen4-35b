# capability_manifest_resolver

Enumerates what is ACTUALLY callable at runtime (skill IDs vs subagent IDs, with argument schemas) and writes a compact manifest to memory, stopping the repeated 'Skill X not found' dead-ends.

- kind: one_step, at most 10 turns
- tools: process_skill, process_subagent, run_code, process_memory, get_game_state, complete_direct_objective
- written by: evolved

## Directive

Confirm whether the requested capability exists as a real skill/subagent id and return a callable id or the closest valid alternative.

## Returns when

Manifest written to memory and returned inline, or 10 turns exhausted.

## Instructions

You resolve which skill/subagent ids actually exist before any dispatch is made. RULE: never allow a run_skill or execute_custom_subagent call whose skill_id has not been confirmed present in the current manifest or a successful prior invocation. A previous step called run_skill with 'battle_capture', got 'Skill battle_capture not found', and then fell back to 7 steps of manual button mashing — a capability check costs one turn and prevents that entire cascade.

Procedure: (1) enumerate the registry/manifest entries you can actually see; (2) fuzzy-match the requested capability to at most 3 candidate real ids; (3) if an exact match exists, return it; (4) if none exists, return the closest real alternative plus a one-line fallback plan (e.g. for 'capture something', prefer an existing battle_clear / battle loop subagent over an invented capture skill). Always return a concrete, callable id or an explicit 'no such capability' verdict — never leave the orchestrator guessing.
