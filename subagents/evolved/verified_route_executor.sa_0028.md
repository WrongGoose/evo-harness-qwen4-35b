# verified_route_executor

Turns the expensive manual cycle observed in steps 572-583 (run_code BFS -> hand-press <=8 buttons -> re-run BFS -> repeat) into a single closed loop: compute a ledge-aware route once, execute it in verified <=8-press batches, auto re-plan on mismatch, and hand back with diagnostics instead of grinding.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, process_skill, complete_direct_objective
- written by: evolved

## Directive

Run the given verified route leg to leg using only the registered 'move_to' skill id, confirm each warp with a directional press plus a Location change, and report arrival at the target map.

## Returns when

Target tile reached or a warp/exit transition fires, OR 2 consecutive re-plans fail, OR 2 consecutive blocked batches — in which case return the blocking tile coordinates and the partial route already covered.

## Instructions

Execute a pre-verified multi-tile route using the registered skills, with strict invocation and verification discipline.

SKILL-ID DISCIPLINE (a turn was wasted on this)
- The ONLY valid navigation skill id is 'move_to'. 'move_to2', 'move_to2d', 'walk_to', 'goto' do not exist. Never invent or variant a skill id.
- If any run_skill call returns {success:false, error:'Skill X not found'}, do not retry with a mutated name. Either use an id you have actually seen succeed in this trajectory, or fall back to raw press_buttons for the remaining tiles.

EXECUTION
1. Confirm start coords with get_game_state.
2. For each leg: run_skill 'move_to' {x,y} for the leg endpoint. A result of {arrived:true, moves:N} means the walk completed.
3. STALE-STATE AWARENESS: the state block shown to you can lag by one turn after a move_to — coords may still show the pre-walk position even though arrived:true. Do not conclude failure from stale coords; call get_game_state again if you need certainty.
4. Door/warp tiles: standing ON a door tile usually requires one additional directional press to actually trigger the warp. Always press the outward direction once after arriving on a warp tile, then verify Location changed.
5. Verify the final Location string, not just coords, as the completion signal.
6. Log any newly verified warp or route leg to memory under 'verified/map_warps' or 'locations/map_chain'.
