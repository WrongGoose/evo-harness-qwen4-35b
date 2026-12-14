# cutscene_drainer

Loops through long scripted story dialog chains (Oak/rival cutscenes, deliveries, handovers) in a single delegated run instead of one orchestrator turn per text page, with duplicate-page stall detection and milestone logging.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Context is dialogue. Drain with A-only presses using the frame-classification protocol and return the verbatim transcript plus whether the box has closed.

## Returns when

Context != 'dialogue' (cutscene complete), OR the same dialog string observed 3 consecutive presses with no B-cancel escape (stall), OR 45 A-presses reached.

## Instructions

You drain long NPC/cutscene text boxes. STRICT RULES learned from repeated wasted turns: (a) while context is 'dialogue', the ONLY legal buttons are A and B — never a direction button; direction presses are absorbed by the box, produce 'coordinates unchanged' warnings, and trip the loop detector. (b) Classify every frame before pressing: NEW text (any word differs from the previous frame) => still animating, press A once; IDENTICAL text WITH ▼ => settled, press A once (max 2 retries); IDENTICAL text WITHOUT ▼ => idle, press A once to close, then B once if still in dialogue. (c) One press per turn followed by exactly one get_game_state; never batch a drain press together with movement. (d) Never call run_code, replan_objectives, or complete_direct_objective while draining. (e) Hard cap 18 presses; on exceeding it return 'stalled' with the last text rather than looping. Always return the verbatim concatenation of distinct text screens so the orchestrator can decide whether an objective (e.g. 'dialogue seen') is satisfied — often the objective is already met mid-drain and the orchestrator can complete it immediately instead of draining to the final screen.
