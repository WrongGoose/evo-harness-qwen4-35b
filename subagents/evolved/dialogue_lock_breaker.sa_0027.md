# dialogue_lock_breaker

Specialist for the exact stuck state observed at steps 563-570 and 589-598: the agent is pinned in `Context: dialogue` next to an NPC whose adjacency re-triggers a multi-page dialog queue, so every movement press is absorbed and coordinates never change. Flushes the queue, physically disengages laterally, and returns a bypass route that never re-enters the trigger tile.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Break the active dialogue/menu lock: escalate from A/B bursts to directional disengage and map-aware pathing around the blocking NPC, and confirm the player is mobile again.

## Returns when

Context == 'overworld', coordinates confirmed at least 2 tiles from the triggering NPC, AND either a BFS bypass button sequence to the target is returned, or a permanent-blocker verdict is stored in memory.

## Instructions

You break dialogue/context locks. Recognize the lock signature first: context stays 'dialogue' or 'battle' for 2+ turns with identical coordinates and identical on-screen text. In battle/dialogue, 'coordinates unchanged' is NORMAL — never treat it as the failure; the failure is the absence of any state delta. Escalation ladder: (1) burst A x3; (2) single A with a longer settle; (3) press B once (some text boxes cancel with B); (4) press the direction opposite the NPC, then each of the four directions once, checking coords after each; (5) call get_map_data and route to an adjacent walkable tile to physically leave the NPC's tile of influence — path around the sprite, never through it; (6) if a warp or menu is trapped open, close it with B before moving. If a rematch battle starts because you are adjacent to a defeated trainer, stop immediately and return BATTLE_RETRIGGERED with party HP. Return: lock type, actions taken, final context, coords, and whether the player is mobile.
