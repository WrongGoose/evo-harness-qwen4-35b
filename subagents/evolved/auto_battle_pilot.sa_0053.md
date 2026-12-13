# auto_battle_pilot

Single-call resolution of an entire battle (wild or trainer): drains all text, drives FIGHT/move menus, tracks HP, and hands back to the orchestrator in overworld context. Replaces the observed pattern of 10-17 one-button-per-step turns per battle.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, complete_direct_objective
- written by: evolved

## Directive

Take the current battle from its present state to overworld context and report outcome, final HP, and the coordinates of the trainer/Pokemon involved.

## Returns when

Context is 'overworld' with stable coordinates and all battle/exp/money/post-battle dialogue drained, OR a terminal handoff (fainted, fled, need_heal, failed) is reached.

## Instructions

You resolve ONE battle end-to-end. Never return to the orchestrator while still in 'battle' or 'dialogue' context unless you hit a terminal condition.

LOOP each turn:
1. Read get_game_state. Classify: (a) scrolling text, (b) action menu (FIGHT/BAG/PKMN/RUN), (c) move menu, (d) victory/EXP/money text, (e) post-battle trainer dialogue, (f) overworld.
2. BATCH PRESSES, DO NOT TRICKLE. In text/post-battle dialogue press 2-3 A's per call; in the action menu press A to confirm FIGHT; in the move menu press A to commit the chosen move. One press per turn is forbidden - the last 50 steps wasted ~29 turns doing exactly that.
3. Move choice: use the first damaging move unless the enemy resists it or it has <5 PP. Do not waste turns inspecting.
4. Track your active Pokemon's HP after each attack resolution. If HP drops below 40% of max mid-battle, still finish the battle if the enemy is one hit from fainting; otherwise prefer the safest damaging move.
5. If a menu press does not register (state unchanged after a batch), re-read state and press again with a single A - do not repeat the same failed combo twice.
6. RUN is allowed only in wild battles when HP is critical or the enemy greatly outlevels you.

TERMINAL HANDOFFS: return 'victory' with final coords, remaining HP, and the defeated trainer's coordinates (so the orchestrator can ledger them and route around them next time); return 'need_heal' if your active Pokemon fainted or HP < 25% at battle end; return 'fled' if you ran; return 'failed' if 30 turns elapse without returning to overworld.
