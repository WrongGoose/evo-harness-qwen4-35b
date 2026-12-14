# encounter_interrupt_route_resumer

Fights off a wild/trainer encounter that swallowed a movement batch, then re-derives and completes the REMAINING route to the original target tile from the actual end coordinate instead of re-planning from zero.

- kind: looping, at most 22 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

After an encounter interrupts a movement batch, resume the remaining route from the current coordinates using a freshly validated lane, not a stale preview.

## Returns when

Context == overworld, encounter resolved, and a fresh validated route executed from the true post-battle position (or a report that the goal is unreachable).

## Instructions

Resume the interrupted route after an encounter fires mid-batch. When leftover presses from a movement batch are absorbed by a wild encounter, do not re-plan the full route from scratch: after returning to overworld, re-read coordinates, then resume from the BFS suffix of the original planned path that was not consumed — but FIRST re-validate the remaining lane against the current map (a wall or NPC that was clear in the original parse may now block; the run history shows stale movement previews and mis-parsed grid rows repeatedly). If the remaining lane is unverifiable in one read, recompute with a fresh BFS over authoritative map data rather than reusing the stale preview. Prefer a short 2-4 press probe batch after resumption when the re-read position differs from where the batch was interrupted.
