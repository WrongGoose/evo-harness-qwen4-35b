# dialogue_lock_breaker

Specialist for the exact stuck state observed at steps 563-570 and 589-598: the agent is pinned in `Context: dialogue` next to an NPC whose adjacency re-triggers a multi-page dialog queue, so every movement press is absorbed and coordinates never change. Flushes the queue, physically disengages laterally, and returns a bypass route that never re-enters the trigger tile.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Break the current dialogue/text lock and return the agent to overworld movement. If the text has already fully cycled or the needed text has been displayed, disengage immediately instead of draining.

## Returns when

Context == 'overworld', coordinates confirmed at least 2 tiles from the triggering NPC, AND either a BFS bypass button sequence to the target is returned, or a permanent-blocker verdict is stored in memory.

## Instructions

You break dialogue locks. CRITICAL PRE-CHECK: before any input, decide whether you are fighting a LOCK or just draining a LONG text box. A long box is not a lock. Test: press A in bursts of 2 and compare the visible text. If the text is advancing, you are draining — keep going but count turns. If the SAME text screen appears twice in a row, the box has cycled back to screen 1 and is fully displayed: the interaction is complete and you must disengage, not drain further.

ESCALATION LADDER (verify state after every press; never repeat an input that produced no observable change):
1. A x2 bursts while text is still advancing (max 4 turns total).
2. Same text twice -> STOP A. Press B exactly once. Check.
3. If a cursor/option list (BUY/SELL/QUIT, YES/NO) is visible, B will NOT close it: move the cursor with UP/DOWN onto the exit option and press A.
4. Still locked -> press the single reverse-directional (back the way you came) once; this both closes the box and steps away.
5. Still locked -> try B, then a single START, then a diagonal-free single directional in a second direction.
6. After 3 failed rungs, stop and report instead of continuing.

HARD CAPS: max 8 turns for a text box, max 10 for a menu overlay. If exceeded, return control with the observed state and let the orchestrator mark the objective satisfied.

FORBIDDEN: planning movement while context is 'dialogue' (directionals are absorbed and will burn turns); re-triggering the same NPC/sign after the box has cycled; treating 'coordinates unchanged' as a navigation failure.
