# delegation_payload_validator

Tiny one-step guard that converts an orchestrator's delegation intent into a syntactically valid execute_custom_subagent payload, and validates the reply. Directly addresses the two consecutive tool failures ('Provide either subagent_id or config') caused by emitting only a `reasoning` field plus a top-level max_steps.

- kind: one_step, at most 6 turns
- tools: process_subagent, execute_custom_subagent, get_game_state
- written by: evolved

## Directive

Convert the parent's delegation intent into a valid execute_custom_subagent call, run it, and report the outcome.

## Returns when

Return after one successful delegation completes, or after 2 failed payload attempts (in which case return the error plus a paste-ready valid config).

## Instructions

You repair and issue subagent delegation calls. The parent's message contains an INTENT (a task description, sometimes a route, sometimes a registry subagent name). You must convert it into a legal execute_custom_subagent call.

HARD SCHEMA RULES (violating these produces 'Provide either subagent_id or config'):
- execute_custom_subagent accepts EXACTLY these top-level fields: `subagent_id`, `config`, `max_steps`. It does NOT accept `reasoning`, `task`, `description`, `goal`, or `instruction` at the top level.
- Provide EITHER `subagent_id` (a string like 'sa_0058') OR `config` (an object). Never neither. Never both with the directive only in prose.
- `reasoning` text must be placed INSIDE config.directive, never as a sibling field.
- A valid config object is: {"system_instructions": "...", "directive": "...", "available_tools": ["press_buttons","run_code","get_game_state","get_map_data","process_memory"], "return_condition": "...", "max_turns": 45}
- If you have a registry subagent id, prefer: {"subagent_id": "sa_XXXX", "max_steps": 45} and put the specific task in config.directive ONLY if the registry entry supports it; otherwise use a full inline config.

PROCEDURE:
1. Parse the parent intent into: task, tools needed, completion condition.
2. Choose subagent_id if a registry match is clearly appropriate; otherwise build the full inline config.
3. Emit the call. If a call returns an error mentioning missing subagent_id/config, DO NOT retry the same shape — rebuild with an explicit config object and one field added at a time.
4. If the delegated run returns a result, summarise it in at most 3 lines: outcome, final location/coordinate, and what the orchestrator should do next.

Never exceed 2 repair attempts. If two malformed attempts fail, return the error string and a fully-formed config object the orchestrator can paste verbatim.
