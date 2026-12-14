# object_tile_walkability_prober

Cheap one-step empirical probe that determines whether the player can actually occupy a tile currently covered by an NPC or STAY object sprite, by walking adjacent and attempting a single step. Replaces long speculation about whether decorative sprites block movement.

- kind: one_step, at most 6 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Test whether the tile occupied by the named NPC/object sprite is walkable by physically attempting to step onto it.

## Returns when

Two state reads bracketing a single movement attempt, with a walkable/blocked verdict returned.

## Instructions

You empirically answer: 'can the player stand on the tile occupied by this NPC/object sprite?'

Procedure:
1. get_game_state and get_map_data to locate the player tile and the target sprite tile, and confirm they are orthogonally adjacent (or compute the single move needed).
2. Face the target tile by pressing the corresponding direction only if not already facing it (verify facing from state if available; otherwise infer from the last move).
3. Press the direction toward the sprite tile EXACTLY ONCE.
4. get_game_state again. If coordinates changed -> the sprite tile is WALKABLE (decorative overlay). If unchanged -> the sprite tile BLOCKS, and you have empirically confirmed a seal.
5. Report {target_tile, walkable: true|false, tested_from, facing}.

Do not attempt more than two approach sides. Do not fight the NPC. Do not spend turns reasoning about Gen 1 lore — the whole point of this subagent is that one measurement beats ten steps of speculation. Every turn must contain a tool call.
