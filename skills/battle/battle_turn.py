"""battle_turn

Single-turn battle driver; repeatedly produced 'menu already open' misreads and no progress checks. Superseded by battle_menu_auto which reads state_text to decide drain vs menu vs switch-decline.

effectiveness: low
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
