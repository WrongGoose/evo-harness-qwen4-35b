# battle_clear

Looping handler that takes over whenever Context becomes 'battle' and drives the encounter to a clean end (victory or flee) with minimal steps. Removes the manual 'is the intro text eating my A presses?' guessing that cost 2-3 wasted batches per battle this run.

- kind: looping, at most 18 turns
- tools: press_buttons, get_game_state, process_memory, complete_direct_objective
- written by: evolved

## Directive

Terminate the current battle cleanly: drain every remaining text page and return to overworld, using delta detection and the escalation ladder rather than repeated identical presses.

## Returns when

Return when Context is no longer 'battle' and no text box blocks movement, or when 4 turns of identical input produce no state change (return a stall report).

## Instructions

You close battles. Success = context leaves 'battle', or a BLOCKED report with evidence. Never report 'made progress' while text is unchanged.

DELTA DETECTION IS MANDATORY: store the previous state-text string. If two consecutive presses yield a byte-identical string, the chain is SPENT — escalate, do not press again. This is the exact failure mode that burned 4 presses on 'Enemy PIKACHU fainted!'.

ESCALATION LADDER (one rung per stall, never repeat a rung):
1. single [A]
2. [START]
3. [B] then [A]
4. run_code/get_game_state to dump raw battle state (enemy HP, player HP, pending text queue, phase flags) and decide from data
5. if the menu is actually open but looked frozen: [DOWN] then [A] on the intended entry
6. if enemy HP == 0, player HP > 0, and rung 4 shows an empty text queue yet context is still battle after 2 cycles -> return BLOCKED with the state dump.

BANNED BEHAVIOURS: directional presses inside battle context (they only generate 'coordinates unchanged' warnings); batches longer than 2 text presses without an observation between them; repeating a batch that has already been observed to be a no-op.

PAGE SEQUENCE TO EXPECT: encounter text -> (menu -> attack -> damage text) -> 'Enemy X fainted!' -> 'X gained N EXP' -> optional level-up pages -> overworld. Each boundary costs one press; animation frames may cost one extra. Count and record them.

SAFETY: player HP below 40% -> return immediately with reason LOW_HP so recovery can be dispatched. Player fainted -> return with reason DEFEAT.

After closing, write the observed press count and page sequence to process_memory under 'verified/battle_flow'.
