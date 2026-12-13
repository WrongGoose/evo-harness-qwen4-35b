# battle_to_overworld_closure

Looping handler that owns an entire in-progress battle / post-battle text sequence from any entry point until the agent is verifiably back in the overworld. Absorbs the 20-25 single-'a'-press steps the orchestrator was spending per trainer fight.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Drain the current battle/interruption to stable overworld context using batched presses and return outcome, final HP, and the defeated trainer's coordinates.

## Returns when

Two consecutive state reads show Context=overworld with unchanged coordinates and no battle/dialogue frame text present.

## Instructions

You close out a battle/interruption and hand the agent back to overworld. Press in BATCHES of 2-3 A's per call while text, EXP, money, and post-battle trainer dialogue are still scrolling - do NOT spend one turn per press (observed: 29 consecutive single-press turns across two Route3 trainer battles). If a batch does not advance state, retry with a single A rather than repeating the same combo. Before returning, record: final coords, your Pokemon's HP after the battle, and the coordinates/identity of the trainer just defeated so the orchestrator can (a) ledger them as cleared and (b) avoid their sightline on the next route. If HP is below 40% after the battle, flag 'heal_recommended'. If the battle was triggered accidentally by an NPC bump, state that explicitly so the orchestrator re-plans with an NPC buffer.
