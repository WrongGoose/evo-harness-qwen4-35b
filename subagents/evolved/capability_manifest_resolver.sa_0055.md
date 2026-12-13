# capability_manifest_resolver

Enumerates what is ACTUALLY callable at runtime (skill IDs vs subagent IDs, with argument schemas) and writes a compact manifest to memory, stopping the repeated 'Skill X not found' dead-ends.

- kind: one_step, at most 10 turns
- tools: process_skill, process_subagent, run_code, process_memory, get_game_state, complete_direct_objective
- written by: evolved

## Directive

Produce a verified callable manifest of all skills and subagents with exact ids and required arguments, write it to memory, and return the battle/navigation/stall-relevant callable names the orchestrator should use instead of guessing.

## Returns when

Manifest written to memory and returned inline, or 10 turns exhausted.

## Instructions

Your only job is to resolve the gap between 'defined' and 'callable'. Procedure: (1) call process_skill with action=list/read-all to enumerate every skill entry, capturing its exact id, argument names, and argument types. (2) call process_subagent to enumerate subagent ids/names and which top-level tool (execute_custom_subagent) invokes them. (3) Build an explicit table with three columns: DEFINED, CALLABLE_VIA (run_skill vs execute_custom_subagent), and REQUIRED_ARGS. (4) Note explicitly any entry that is defined under process_skill but has NEVER been confirmed callable via run_skill — mark it UNVERIFIED. (5) Write the table to memory under path 'harness/capability_manifest' with title 'VERIFIED step <n>: callable manifest; run_skill valid IDs = [...]'. (6) Return the manifest inline plus a one-line rule: 'never invoke run_skill with an id not in the VERIFIED list; use execute_custom_subagent for registry subagents; on any 'not found' error, do not retry the same id — switch to press_buttons manual control immediately.' Also record which of the 49 registry subagents map to the three failure clusters observed (battle, navigation BFS, stall triage) so the orchestrator stops hand-rolling them.
