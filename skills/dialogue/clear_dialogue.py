"""clear_dialogue

While Context dialogue: press A; if context still dialogue after A, break facing with a directional (one A then directional if position unchanged). Stops as soon as context leaves dialogue or after 10 iterations. Use after ANY NPC interaction to end scripts without re-triggering.

effectiveness: high
"""
import re

def get_ctx_pos():
    st = tools['get_game_state']()
    txt = str(st)
    m = re.search(r'Game State:\s*([A-Za-z_]+)', txt)
    ctx = m.group(1).lower() if m else 'overworld'
    p = st.get('player_position') or {}
    return ctx, (p.get('x'), p.get('y'))

result = {'done': False, 'iters': 0}
prev_pos = None
for it in range(10):
    ctx, pos = get_ctx_pos()
    if ctx != 'dialogue':
        result = {'done': True, 'iters': it, 'final_ctx': ctx}
        break
    if prev_pos == pos and it >= 1:
        # A is not advancing the script (already at tail or locked facing): break facing
        tools['press_buttons'](buttons=['A'], reasoning='ANALYZE: Dialogue ctx unchanged, one A. PLAN: single A then directional to break facing without re-firing script.')
        tools['press_buttons'](buttons=['DOWN'], reasoning='ANALYZE: Still in dialogue with no progress. PLAN: one DOWN to break facing so script does not re-trigger.')
    else:
        tools['press_buttons'](buttons=['A'], reasoning='ANALYZE: Dialogue active (ctx=dialogue). PLAN: single A to advance script toward effect/exit.')
    prev_pos = pos
    result['iters'] = it + 1
    result['done'] = False
if not result.get('done'):
    result['note'] = 'hit iteration cap; context still dialogue'
