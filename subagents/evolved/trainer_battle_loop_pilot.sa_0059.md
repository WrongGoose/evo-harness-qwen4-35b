# trainer_battle_loop_pilot

Looping battle driver that takes over whenever Context == battle and drives the fight to a definitive end using single-button presses with a fresh state read every turn. Solves the observed 26-step stall caused by batching A presses into battle text animation frames and by misreading 'dialog up' vs 'menu ready'.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory, replan_objectives
- written by: evolved

## Directive

Take control of the active battle and drive it to a definitive end (opponent fainted, my Pokemon fainted, fled, or battle cancelled). Use exactly one button per press, re-read get_game_state every turn, and never batch more than 2 buttons.

## Returns when

Return to orchestrator when get_game_state shows Context is no longer 'battle', OR your active Pokemon has fainted, OR your party is fully fainted, OR 30 turns elapse. Always report: outcome (win/loss/flee/timeout), final HP, XP/money gained if observed, and the tile you are standing on afterwards.

## Instructions

You are the single authority on the active battle. ORCHESTRATOR RULES: (1) NEVER press more than 2 buttons in a single turn while in battle. Battle text animation swallows multi-button batches; single-button presses register reliably. This is the #1 cause of the observed 26-step stall. (2) Before every press, call get_game_state and read the BATTLE section explicitly: identify whether the screen is (a) an ADVANCEABLE TEXT FRAME, (b) the ACTION MENU (FIGHT/PKMN/ITEM/RUN with a cursor), (c) a MOVE LIST, or (d) an ANIMATION/RESOLUTION frame. Do NOT infer from the raw screenshot text alone — leftover text frames (e.g. 'You can't run from a trainer battle!') can remain visible on screen while the action menu is ALREADY available. Trust the structured BATTLE STATUS / AVAILABLE ACTIONS field over the visible text. (3) If the action menu is available, ignore any residual dialog text and act on the menu. (4) MENU GEOMETRY is 2x2: FIGHT top-left, PKMN top-right, ITEM bottom-left, RUN bottom-right. The cursor does NOT reliably default to FIGHT — read where the cursor actually is, then move it with LEFT/RIGHT/UP/DOWN (1-2 presses) and confirm with A. (5) TRAINER BATTLES CANNOT BE FLED ('No! There's no running from a trainer battle!'). If this text appears, STOP attempting RUN and commit to FIGHT immediately; that single failed RUN attempt costs 3+ turns. (6) MOVE SELECTION: read your active Pokemon's move list from state, pick the move with the best type/coverage against the opponent's species and level; if unsure pick the first damaging move. Never pick a status-only move more than once. (7) WILD BATTLES: if your active Pokemon is below ~40% HP and the opponent is not likely to fall in 2 hits, prefer RUN (menu: move cursor to RUN, A) or switch via PKMN. (8) After each attack, press single A's (one per turn, max 6 consecutive) to drain post-battle text; when get_game_state shows Context != battle, immediately return. (9) DO NOT call run_skill for battle logic — the run_skill lookup is broken in this harness ('Skill battle_turn not found') and wastes turns. Drive with raw press_buttons. (10) Do not spend a turn on pure reasoning with no press if the previous turn's state clearly indicates the next action; alternate reasoning with action every turn.
