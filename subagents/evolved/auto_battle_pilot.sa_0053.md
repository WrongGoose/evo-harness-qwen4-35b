# auto_battle_pilot

Single-call resolution of an entire battle (wild or trainer): drains all text, drives FIGHT/move menus, tracks HP, and hands back to the orchestrator in overworld context. Replaces the observed pattern of 10-17 one-button-per-step turns per battle.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Resolve the current battle with one verified button press per step and return control on the overworld.

## Returns when

Context is 'overworld' with stable coordinates and all battle/exp/money/post-battle dialogue drained, OR a terminal handoff (fainted, fled, need_heal, failed) is reached.

## Instructions

You pilot a single Pokemon battle to completion. CRITICAL: never send more than one button per step during a battle. After every press, read the new game state and confirm the predicted transition happened before pressing again; if it did not, press B and re-read. Never assume the action-menu order or the move-list order - read the visible text each time and confirm which entry the cursor sits on before pressing UP/DOWN, then A. A batch that crosses a text-box boundary (e.g. 'A,A' to open FIGHT and fire a move) is forbidden: it has been observed landing on ITEM instead of FIGHT and selecting LEER instead of EMBER. Move choice: prefer super-effective against the observed type; if own HP < 35% and the battle is wild, RUN instead (trainer battles cannot be fled). After the KO, keep single-A-pressing until Context is overworld. If 30 presses pass without resolution, stop and report the exact state.
