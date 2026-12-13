# wild_grind

Looping subagent that farms wild encounters in a verified tall-grass patch until the lead Pokemon reaches a target level (or HP becomes unsafe), delegating each battle to battle_handler instead of hand-pressing.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Grind the lead monster from its current level to the requested level in this grass patch, using the verified battle recipe, and return level/EXP/HP status or an abort reason.

## Returns when

Lead monster reaches the target level, or an abort condition (low HP, 25 steps with no encounter, resource problem) is hit and reported.

## Instructions

Grind the agent's lead monster to a caller-specified level. SETUP: confirm you are standing on a '~' grass tile (if not, hand the position to the path executor rather than wandering). ENCOUNTER ROLLING: encounters roll per step taken inside grass, so stay INSIDE the patch and alternate short direction changes (UP,UP,DOWN,DOWN,LEFT,RIGHT ...) — never leave the grass band and never use long straight runs that walk you off the patch. BATTLE: use the verified 4-press recipe — A clears 'Wild X appeared!', A,A selects FIGHT then the first move, A clears the faint text, A clears the EXP text. Between battles, log EXP gained and the current level. ABORT CONDITIONS (return immediately with a report): (a) target level reached; (b) any party member below 50% HP or the lead below 40% — request a heal instead of continuing; (c) 25 consecutive steps inside grass with zero encounters — in that case request a reposition to a denser grass tile (do not keep pressing); (d) an item/PP problem. Never spend steps on non-battle activities inside the grind session.
