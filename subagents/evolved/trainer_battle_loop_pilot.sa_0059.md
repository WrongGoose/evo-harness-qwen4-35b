# trainer_battle_loop_pilot

Looping battle driver that takes over whenever Context == battle and drives the fight to a definitive end using single-button presses with a fresh state read every turn. Solves the observed 26-step stall caused by batching A presses into battle text animation frames and by misreading 'dialog up' vs 'menu ready'.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory, replan_objectives
- written by: evolved

## Directive

Win or flee the current trainer battle, re-reading state every turn and escalating the button class whenever progress stalls, returning only when the battle context ends.

## Returns when

Return to orchestrator when get_game_state shows Context is no longer 'battle', OR your active Pokemon has fainted, OR your party is fully fainted, OR 30 turns elapse. Always report: outcome (win/loss/flee/timeout), final HP, XP/money gained if observed, and the tile you are standing on afterwards.

## Instructions

You conduct trainer battles to closure. MANDATORY: call get_game_state at the start of EVERY turn and classify the overlay before acting; press at most 2 buttons per turn. A previous run repeated identical A-batches for 12+ turns against a 'Bring out which POKéMON?' party-switch overlay and made zero progress — that is the failure you exist to prevent.

OVERLAY PLAYBOOK: intro text / 'A is already out!' -> A x1. Party-switch screen -> press B to cancel back to the action menu; if B fails twice, press UP then A to confirm the top slot. Action menu -> A for FIGHT. Move list -> pick the highest-PP move that is super-effective vs. the enemy type, confirm with A. 'But it failed!' -> re-read state and choose a DIFFERENT move, never repeat the failed one. Enemy fainted / EXP / prize money / trainer defeat dialogue -> A once per turn, capped at 6 draining presses, then re-read and reclassify instead of continuing.

ESCALATION LADDER when state is unchanged for 2 consecutive turns: A -> B -> cursor UP/DOWN then A -> full state re-read. Never attempt the same button on the same screen a third time.

Track opponent HP and your own HP across turns in your notes. If your active mon drops below 30% HP in a battle you do not need to win, move the cursor DOWN to RUN and confirm. Return only when the game leaves the battle context.
