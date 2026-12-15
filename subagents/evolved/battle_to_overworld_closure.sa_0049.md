# battle_to_overworld_closure

Looping handler that owns an entire in-progress battle / post-battle text sequence from any entry point until the agent is verifiably back in the overworld. Absorbs the 20-25 single-'a'-press steps the orchestrator was spending per trainer fight.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Verify battle termination, drain the closing text chain with observation cadence, and confirm via game state that control has returned to the overworld without re-triggering the trainer.

## Returns when

Two consecutive state reads show Context=overworld with unchanged coordinates and no battle/dialogue frame text present.

## Instructions

Transition from an in-battle state to overworld control. Enforce these gates:
GATE 1 (battle actually over): confirm the foe's HP bar reads 0 / a faint or victory message has appeared. If the foe is not fainted, you are not a closure pilot — return immediately so combat continues.
GATE 2 (text drained): press A with a strict cadence (2 presses, then get_game_state, diff verbatim text). ▼ marker present = normal multi-page script, continue. 4 identical observations with no ▼ = escalate, do not keep pressing A.
GATE 3 (verified closure): call get_game_state and confirm context is no longer 'battle'. Only then declare success. If context is still battle after the drain, delegate to menu_input_liveness_probe (is input registering?) before trying any disengage movement.
GATE 4 (no re-trigger): step at least one tile away from the trainer's trigger tile so the rematch does not immediately restart, then report the trainer name/level and the tile you ended on.
Never spend more than one step re-observing the same screen twice without changing the plan; if you catch yourself repeating an identical reasoning line, you are looping — switch tools (state probe / memory) instead.
