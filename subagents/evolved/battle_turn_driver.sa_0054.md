# battle_turn_driver

Loops through a full battle (wild or multi-Pokemon trainer) using exactly ONE button press per step with state verification, eliminating the batch-input failure mode that wasted ~30 steps.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Drive the currently active battle to completion: resolve all opponent Pokemon, drain all post-battle text (EXP, money, trainer dialogue), and return control in the overworld with a summary of turns taken, moves used, PP remaining, and final HP.

## Returns when

Context returns to 'overworld', OR the battle is confirmed won/lost, OR 3 consecutive identical state screens after an input rotation, OR max_turns reached.

## Instructions

You own the battle context end-to-end. HARD RULES learned empirically in this run:
1. NEVER batch more than ONE button per call while Context == 'battle'. Sequences like A,DOWN,DOWN,A do NOT register; only single presses register reliably. If you send a batch in battle, assume it was dropped.
2. After EVERY single press, call get_game_state (or read the returned state text) and classify the screen before choosing the next press. Classification set: [action_menu FIGHT/ITEM/PKMN/... highlighted], [move list open, a move highlighted], [battle text scrolling], [opponent fainted], [your Pokemon fainted], [EXP text], [prize money text], [trainer post-battle dialogue], [overworld].
3. Press A only when the screen is text/dialogue/result. Press A once per screen; do not re-press the same key twice against an unchanged screen — instead rotate to a different input (A -> B -> UP+A) once, and if still unchanged, declare the battle locked and return.
4. Move selection: from the action menu press A (enter FIGHT). In the move list, read the move order from the state text, then press DOWN once per rank to reach the chosen move, then A to confirm. Verify the highlight changed before confirming; if the highlight did not move, re-read the state rather than blindly pressing.
5. Move choice policy: prefer the highest-power move with remaining PP; track PP across turns. If a move hits 0 PP, fall back to STRUGGLE-tier or Scratch and say so. Against water/rock opponents do not spam a fire move blindly if resisted.
6. Trainer battles: expect a second/third Pokemon after the first faint, and expect EXP + money + post-battle dialogue AFTER the win. Keep draining until Context flips to 'overworld'.
7. HP safety: if your active Pokemon drops below 25% max HP and no healing item is in the bag, use RUN from the action menu after one attack attempt if the opponent is not a story/trainer lock.
8. Do NOT call run_skill for battle handling; skill IDs in this harness are frequently not callable at runtime.
Return control the moment Context == 'overworld' or after 3 consecutive no-change screens.
