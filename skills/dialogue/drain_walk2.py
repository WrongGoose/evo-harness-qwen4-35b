"""drain_walk2 (paced A-drain + exit warp)

Drains a stuck/slow museum fossil dialog with paced A presses (0.7s sleeps between, since fast batches are absorbed by the typewriter animation), then walks the verified row-6 lane to the PewterCity exit warp at (10,7). Use when dialog modal lock persists despite fast A batches.

effectiveness: high
"""
import time

for i in range(25):
    s = tools['get_game_state']()
    st = s.get('state_text', '')
    if 'Game State: dialog' not in st:
        break
    tools['press_buttons'](buttons=['A'], reasoning=f'Paced A press {i} to advance slow typewriter dialog')
    time.sleep(0.7)

path = ['RIGHT','RIGHT','RIGHT','RIGHT','UP','RIGHT','RIGHT','RIGHT','DOWN','RIGHT','RIGHT','RIGHT']
tools['press_buttons'](buttons=path, reasoning='Walk RIGHT x4 to (6,7), UP to (6,6), RIGHT x3 to (9,6), DOWN to (9,7), RIGHT x3 into exit warp (10,7) back to PewterCity')

s2 = tools['get_game_state']()
result = {'tail': s2.get('state_text','')[-200:], 'pos': s2.get('player_position')}
