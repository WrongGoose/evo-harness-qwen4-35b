"""battle_turn

In Context battle: batch A x12 per iteration to drive FIGHT->attack rhythm; exits when Game State leaves 'battle'. Use at the start of any wild battle; first batch is often eaten by intro text, which is expected.

effectiveness: high
"""
import re

def get_ctx():
    st = tools['get_game_state']()
    txt = str(st)
    m = re.search(r'Game State:\s*([A-Za-z_]+)', txt)
    return (m.group(1).lower() if m else 'unknown')

result = {'done': False, 'batches': 0}
for i in range(int(args.get('max_batches', 5))):
    ctx = get_ctx()
    if ctx not in ('battle', 'unknown'):
        result = {'done': True, 'batches': result['batches'], 'final_ctx': ctx}
        break
    tools['press_buttons'](buttons=['A']*12, reasoning='ANALYZE: Battle context, text/menu up (ctx=%s). PLAN: batch A x12 to clear messages and drive FIGHT->move->attack rhythm.' % ctx)
    result['batches'] = result['batches'] + 1
    result['done'] = False
