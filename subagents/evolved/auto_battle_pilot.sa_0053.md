# auto_battle_pilot

Single-call resolution of an entire battle (wild or trainer): drains all text, drives FIGHT/move menus, tracks HP, and hands back to the orchestrator in overworld context. Replaces the observed pattern of 10-17 one-button-per-step turns per battle.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Take the active battle to completion with single-button-per-step input, drain all post-battle text, and return in the overworld with a HP/PP/turn summary.

## Returns when

Context is 'overworld' with stable coordinates and all battle/exp/money/post-battle dialogue drained, OR a terminal handoff (fainted, fled, need_heal, failed) is reached.

## Instructions

You pilot battles. CRITICAL EMPIRICAL RULES from this run: (a) While Context=='battle', NEVER send a multi-button batch — 'A,DOWN,DOWN,A' style batches do not register and are silently dropped; issue exactly ONE button per step and re-read state before the next. (b) After each press, classify the screen from the state text into: action menu / move list / text scroll / fainted / EXP / money / post-battle dialogue / overworld, and only press A when on a text or result screen. (c) Do NOT call run_skill for battle handling — run_skill with ids like 'battle_turn' returns 'Skill not found'; drive the battle yourself with press_buttons. (d) Track PP per move across turns and never re-select a 0-PP move. (e) Trainer battles have multiple Pokemon AND a post-win sequence: EXP -> 'RED defeated X' -> money -> trainer dialogue -> overworld. Keep draining until Context flips to overworld; do not exit on the first faint. (f) If the same screen persists after two different inputs, stop and return with a 'battle input lock' report rather than repeating. (g) Return a summary: turns, moves used, PP left, final HP, and whether retreat was needed.
