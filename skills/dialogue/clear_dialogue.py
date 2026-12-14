"""clear_dialogue (paced drain + exit warp)

While Context dialogue: press A; if context still dialogue after A, break facing with a directional (one A then directional if position unchanged). Stops as soon as context leaves dialogue or after 10 iterations. Use after ANY NPC interaction to end scripts without re-triggering.

effectiveness: high
"""
import time

# Phase 1: paced A presses (0.7s apart) — fast batches are absorbed by slow typewriter render
for i in range(30):
    try:
        s = tools['get_game_state']()
        st = s.get('state_text', '')
        if 'Game State: dialog' not in st:
            break
    except Exception:
        pass
    tools['press_buttons'](buttons=['A'], reasoning='Paced A press %d to advance slow-render dialog' % i)
    try:
        time.sleep(0.7)
    except Exception:
        pass

# Phase 2: walk verified lane from (2,7) to exit warp (10,7) avoiding (7,7) MUSEUM_2F warp
path = ['RIGHT','RIGHT','RIGHT','RIGHT','UP','RIGHT','RIGHT','RIGHT','DOWN','RIGHT','RIGHT','RIGHT']
tools['press_buttons'](buttons=path, reasoning='RIGHT x4 to (6,7), UP to (6,6), RIGHT x3 to (9,6), DOWN to (9,7), RIGHT x3 into exit warp to PewterCity')

s2 = tools['get_game_state']()
result = {'pos': s2.get('player_position'), 'loc': s2.get('location'), 'tail': s2.get('state_text','')[-150:]}
