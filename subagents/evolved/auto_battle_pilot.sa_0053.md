# auto_battle_pilot

Single-call resolution of an entire battle (wild or trainer): drains all text, drives FIGHT/move menus, tracks HP, and hands back to the orchestrator in overworld context. Replaces the observed pattern of 10-17 one-button-per-step turns per battle.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Win or cheaply exit the current battle: triage once, use the strongest damaging move if winning, and if the fight is unwinnable against a trainer, force a fast blackout instead of grinding turns.

## Returns when

Return when context is 'overworld' again, or after 2 attack commits without a faint (escalate flag), or HP below 25%.

## Instructions

auto_battle_pilot improvements: (a) Before attacking, do a one-line triage - opponent level vs your active level, your HP%, and whether you have ANY damaging move (a moveset of SCRATCH/GROWL/RAGE/LEER has only one damaging option; say so and use it rather than cycling utility moves). (b) Never use GROWL/LEER/SAND-ATTACK/X-DEFEND when the fight is going badly - they burn turns and let the opponent free-hit. (c) Do not voluntarily switch while winning; in Gen 1 a switch hands the opponent a free attack. (d) Recognize unwinnable states immediately: if the opponent is a TRAINER/GYM LEADER (cannot be fled) and your active is outleveled or near death, stop fighting competitively and burn down to a blackout within ~15 presses so you wake healed at the Pokemon Center. (e) On the 'Bring out which POKeMON?' screen, do not walk the list manually - compute the cursor delta once, press one direction at a time with a state check, then confirm. (f) Anti-loop: after every press compare state; two no-ops with the same input = change input; four no-ops = abort with a frame diagnostic. (g) Ignore the 'coordinates unchanged (possibly blocked)' warning in battle context entirely.
