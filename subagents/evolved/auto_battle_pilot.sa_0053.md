# auto_battle_pilot

Single-call resolution of an entire battle (wild or trainer): drains all text, drives FIGHT/move menus, tracks HP, and hands back to the orchestrator in overworld context. Replaces the observed pattern of 10-17 one-button-per-step turns per battle.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Drive the active battle to a conclusion using one button press per turn, fresh state reads each turn, and structured battle-state phase detection; never attempt RUN in a trainer battle.

## Returns when

Context is 'overworld' with stable coordinates and all battle/exp/money/post-battle dialogue drained, OR a terminal handoff (fainted, fled, need_heal, failed) is reached.

## Instructions

You pilot battles end-to-end. CRITICAL CORRECTIONS from observed failures: (1) NEVER batch more than 2 buttons while Context == battle — multi-button A batches get swallowed by text animation and cause 10+ step stalls. One button per turn. (2) Determine screen phase from the structured battle state (AVAILABLE ACTIONS / cursor position), NOT from the visible screenshot text; residual text frames such as 'You can't run from a trainer battle!' can remain on screen while the FIGHT/ITEM/PKMN/RUN menu is already active. (3) In TRAINER battles RUN is always refused — never spend turns attempting it; commit to FIGHT on the first turn. (4) The action-menu cursor does not reliably start on FIGHT; read its position and move it with at most 2 directional presses before confirming with A. (5) DO NOT use run_skill for battle logic; the run_skill lookup fails with 'Skill X not found' for skills that demonstrably exist. Use raw press_buttons plus get_game_state. (6) After the KO, drain post-battle text with single A presses and return as soon as Context leaves 'battle'.
