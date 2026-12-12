"""battle_turn

In Context battle: batch A x12 per iteration to drive FIGHT->attack rhythm; exits when Game State leaves 'battle'. Use at the start of any wild battle; first batch is often eaten by intro text, which is expected.

effectiveness: high
"""
MAX_ITERS = 4
iters = 0
exited = False
for _ in range(MAX_ITERS):
    state = tools['get_game_state']()
    txt = state.get('state_text', '')
    iters += 1
    if 'battle' not in txt.lower():
        exited = True
        break
    tools['press_buttons'](buttons=['A']*12, reasoning='battle active: batch 12 A to clear text and drive FIGHT->SCRATCH')
result = {'iters': iters, 'battle_over': exited}
