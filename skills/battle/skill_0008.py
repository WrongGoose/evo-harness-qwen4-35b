"""battle_run_escape

Rewritten: deterministic Gen1 run escape. Advances battle text, navigates the 2x2 action menu (FIGHT -> DOWN -> ITEM -> RIGHT -> RUN -> A), drains the escape text and verifies the context returned to overworld. The agent's manual equivalent wasted 3 steps mis-selecting the menu at step 5594-5597; this skill should be invoked instead of hand-pressing whenever the encounter has no XP/catch value.

effectiveness: high
"""
state = tools['get_game_state']()
log = []
cap = int(args.get('max_presses', 14))
pressed = 0

for i in range(4):
    state = tools['get_game_state']()
    if str(state.get('context', 'overworld')) != 'battle':
        break
    if pressed >= cap:
        break
    tools['press_buttons'](buttons=['A'], reasoning='advance wild battle intro text toward action menu')
    pressed += 1
    log.append('A%d' % i)

state = tools['get_game_state']()
if str(state.get('context', 'overworld')) == 'battle':
    tools['press_buttons'](buttons=['DOWN', 'RIGHT', 'A'], reasoning='select RUN in Gen1 action menu and confirm')
    pressed += 3
    log.append('DOWN RIGHT A')

for i in range(6):
    state = tools['get_game_state']()
    if str(state.get('context', 'overworld')) != 'battle':
        break
    if pressed >= cap:
        break
    tools['press_buttons'](buttons=['A'], reasoning='drain escape text back to overworld')
    pressed += 1
    log.append('drainA%d' % i)

state = tools['get_game_state']()
result = {
    'context': state.get('context'),
    'escaped': str(state.get('context', 'overworld')) != 'battle',
    'position': state.get('player_position'),
    'location': state.get('location'),
    'pressed': pressed,
    'log': log,
}
