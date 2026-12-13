"""walk_path_1990

Executes a hardcoded button path (Route22 (8,6) -> east grass patch (33,11) computed via ledge-aware BFS). Use once to reach grinding spot.

effectiveness: high
"""
path = ['DOWN','DOWN','DOWN','DOWN','LEFT','LEFT','LEFT','DOWN','DOWN','DOWN','DOWN','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','RIGHT','UP','UP','UP']
target = (33, 11)
moves = 0
stuck = 0
last = None
res = {}
for b in path:
    st = tools['get_game_state']()
    pos = st.get('player_position', {})
    px, py = pos.get('x', -1), pos.get('y', -1)
    if (px, py) == target:
        break
    if last == (px, py):
        stuck += 1
        if stuck >= 4:
            break
    else:
        stuck = 0
    last = (px, py)
    r = tools['press_buttons'](buttons=[b], reasoning=f'walk_path_1990: step {moves} pressing {b} toward (33,11)')
    moves += 1
    res = r
st = tools['get_game_state']()
pos = st.get('player_position', {})
result = {'arrived': (pos.get('x'), pos.get('y')) == target, 'pos': (pos.get('x'), pos.get('y')), 'moves': moves, 'state': st.get('game_state', st.get('state_text', ''))[:100] if isinstance(st.get('game_state', ''), str) else st.get('game_state')}
