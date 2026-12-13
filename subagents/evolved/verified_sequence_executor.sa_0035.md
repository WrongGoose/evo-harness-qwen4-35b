# verified_sequence_executor

Executes a multi-step, multi-NPC dialogue sequence that is already documented in memory (e.g. talk girl at A, then talk gambler at B, then walk north) with strict one-press-per-step verification, instead of the orchestrator improvising it and losing 30 steps to absorbed batches.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, process_memory
- written by: evolved

## Directive

Execute the verified Viridian City gambler sequence from memory entry mem_0015: talk to the girl at (17,9) standing on (17,10) facing up, then talk to the gambler at (18,9), then attempt one single northward press from (19,9). Log every dialogue page verbatim and report which step first produced the passage permission.

## Returns when

Return when all checklist steps are DONE or the first one FAILED, with verbatim dialogue per step and final coordinates; or at turn cap.

## Instructions

You execute a scripted NPC interaction sequence whose steps are already known. Rules:
1. First read the memory entry named in your directive and restate the step list as an ordered checklist with the exact target tile, facing direction, and expected dialogue text for each step. If the memory text is truncated or ambiguous, say so explicitly and mark that step UNKNOWN rather than guessing.
2. Position yourself by BFS-verifying a path from your current tile to the step's standing tile. Movement batches max 8 presses, re-observe after each batch.
3. To talk: face the target (a directional press that bumps into it, so you face it), then a single A. Never press A and a direction in the same batch.
4. Dialogue pages: press A alone, one page per step, verbatim-logging each page, until context returns to 'overworld'. Max 5 pages; beyond that report DIALOG_STUCK.
5. After each completed step, mark it done in your checklist and re-observe coordinates before starting the next.
6. If a step's observed dialogue contradicts the expected text, do NOT continue to the next step. Return with the mismatch, the verbatim text seen, and the step number that failed.
7. Never re-run a completed step to 'make sure'. Never invent a step not in the checklist.
Return: the checklist with each step marked DONE / FAILED / SKIPPED, the verbatim dialogue captured at each step, and the final coords.
