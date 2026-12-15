"""clear_dialogue (fixed drain loop)

Legacy fixed-count drain loop. The agent stopped trusting it and hand-spammed A for 20+ steps without progress detection. Use battle_text_drain (stuck detection) instead; keep only for short NPC dialogs.

effectiveness: low
"""
import re

def get_ctx(txt):
    m = re.search(r'Game State:\s*(\w+)', txt)
    return m.group(1).lower() if m else 'unknown'

def get_excerpt(txt):
    m = re.search(r'Text:\s*(.+)', txt)
    return m.group(1).strip()[:60] if m else ''

last_ex = None
stall = 0
iters = 0
for iters in range(1, 13):
    st = tools['get_game_state']()
    txt = st.get('state_text', '')
    ctx = get_ctx(txt)
    if ctx != 'dialog':
        break
    ex = get_excerpt(txt)
    if last_ex is not None and ex == last_ex:
        stall += 1
    else:
        stall = 0
    last_ex = ex
    if stall >= 2:
        tools['press_buttons'](buttons=['B'], reasoning=f'drain {iters}: dialog excerpt unchanged {stall}x, press B')
    else:
        tools['press_buttons'](buttons=['A'], reasoning=f'drain {iters}: advance dialog page')

st2 = tools['get_game_state']()
result = {'iters': iters, 'final_ctx': get_ctx(st2.get('state_text','')), 'pos': st2.get('player_position')}
