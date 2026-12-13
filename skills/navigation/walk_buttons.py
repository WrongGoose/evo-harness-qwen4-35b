"""walk_buttons

Execute a list of directional button presses one at a time with position checks, stuck detection, and auto dialogue clearing. Args: {'buttons': ['UP','LEFT',...], 'clear_dialogue_on_menu': true}. Stops early if stuck 3x.

effectiveness: high
"""
buttons = args.get('buttons', [])
log = []
last_pos = None
stuck = 0
location = None
for i, b in enumerate(buttons):
    st = tools['get_game_state']()
    txt = st.get('state_text', '') if isinstance(st, dict) else str(st)
    gs = st.get('game_state', '') if isinstance(st, dict) else ''
    pos = st.get('player_position', {}) if isinstance(st, dict) else {}
    location = st.get('location', location) if isinstance(st, dict) else location
    # clear any non-overworld state (dialogue/menu) with A or B
    if gs and gs != 'overworld':
        tools['press_buttons'](buttons=['A'], reasoning=f'walk_buttons step {i}: clear dialogue state {gs}')
        continue
    px, py = pos.get('x', -1), pos.get('y', -1)
    before = (px, py, location)
    tools['press_buttons'](buttons=[b], reasoning=f'walk_buttons step {i}: {b} at ({px},{py}) {location}')
    st2 = tools['get_game_state']()
    pos2 = st2.get('player_position', {}) if isinstance(st2, dict) else {}
    loc2 = st2.get('location', location) if isinstance(st2, dict) else location
    after = (pos2.get('x', -1), pos2.get('y', -1), loc2)
    log.append({'step': i, 'btn': b, 'from': before, 'to': after})
    if before == after and b in ('UP','DOWN','LEFT','RIGHT'):
        stuck += 1
        if stuck >= 3:
            break
    else:
        stuck = 0
    # stop if location changed and no more intent (warp happened)
    if loc2 != location and before[2] != loc2:
        # location changed: continue list but note it
        pass
result = {'log': log, 'final_location': location, 'final_pos': last_pos, 'steps_done': len(log)}
