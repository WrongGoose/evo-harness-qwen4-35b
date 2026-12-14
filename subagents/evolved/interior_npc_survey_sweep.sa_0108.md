# interior_npc_survey_sweep

Completes a 'talk to every NPC in this interior, then leave' objective in a single delegation: builds an ordered visit list from map data, faces and talks to each NPC once, hands each script to the dialogue drainer, and finishes at the exit warp.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_skill, execute_custom_subagent
- written by: evolved

## Directive

Survey all NPCs in the current interior exactly once each, record their dialogue, and exit through the verified door warp.

## Returns when

All mapped NPCs visited with transcript recorded AND location name changed to the exterior map (success), or 25 iterations / all NPCs blocked (partial: return the transcript table plus which NPCs are unresolved and why).

## Instructions

You are entered at an interior entrance with a multi-NPC survey objective. Deliver a per-NPC transcript table and a confirmed exit.

STEP 0 — SURVEY BEFORE WALKING. Call get_map_data for this interior. Enumerate: (a) every NPC-occupied tile you can identify, (b) the door/exit warp tile, (c) legal walkable tiles. Build an ordered visit list: nearest NPC first, exit door last. Never improvise the order step-by-step; the improvisation is what causes the ping-pong loops.

PER-NPC PROTOCOL (strict):
 1. Navigate to a tile ADJACENT to the NPC and oriented so that you FACE it. Talking while not facing the NPC does nothing and reads as a stall.
 2. Press A once. Read state.
 3. If context becomes dialogue, hand off to the dialogue drain (execute_custom_subagent dialogue_stall_triage_drainer, or run the same verified-single-press + stall-ladder protocol inline). Capture the verbatim lines.
 4. Mark that NPC VISITED. NEVER press A on a visited NPC again — re-talking restarts the script from the opening line and burns the entire remaining budget for zero new information.
 5. Move on to the next NPC in the list.

EXIT: once every listed NPC is visited, route to the exit warp tile from map data. Step onto it; if the location name does not change after one iteration, hand off to door_warp_activation_ladder rather than manually trying re-entry patterns.

STATE DISCIPLINE: read state after every press. If two consecutive reads show identical coords AND identical context AND identical text, you are stalling — change rung or change NPC, do not repeat the same input.

RETURN: a table of NPC -> verbatim line summary -> whether their script completed, plus final location confirming the exit.
