"""walk_path_safe (battle-aware batch executor)

Executes a pre-computed button path one press at a time inside a single skill step. After every press it re-reads game state: if a wild/trainer battle interrupts, it resolves it (open FIGHT menu, 2 DOWNs to Ember, A, dismiss text) and then RESUMES the path from where it stopped. Handles dialogue by pressing A. Reports final position/location/presses/battles via result. Use for long BFS routes through grass where interruptions eat presses (Route3 north pocket trek).

effectiveness: high
"""
result = {'ok': False, 'pressed': 0, 'battles': 0, 'pos': None, 'location': None, 'err': None}
try:
    path = list(args.get('buttons', []))
    i = 0
    guard = 0
    while i < len(path) and guard < 500:
        guard += 1
        st = tools['get_game_state']()
        txt = st.get('state_text', '') or ''
        if 'overworld' in txt:
            b = path[i]
            tools['press_buttons'](buttons=[b], reasoning='walk_path_safe: %s (%d/%d)' % (b, i+1, len(path)))
            result['pressed'] += 1
            i += 1
        elif 'FIGHT' in txt and 'RUN' in txt:
            result['battles'] += 1
            tools['press_buttons'](buttons=['A'], reasoning='battle: open fight move menu')
            tools['press_buttons'](buttons=['DOWN'], reasoning='battle: cursor down 1')
            tools['press_buttons'](buttons=['DOWN'], reasoning='battle: cursor down 2 (Ember)')
            tools['press_buttons'](buttons=['A'], reasoning='battle: use Ember')
            for _ in range(8):
                st = tools['get_game_state']()
                txt = st.get('state_text', '') or ''
                if 'FIGHT' in txt and 'RUN' in txt:
                    break
                if 'overworld' in txt:
                    break
                tools['press_buttons'](buttons=['A'], reasoning='battle: dismiss KO/EXP text')
        else:
            tools['press_buttons'](buttons=['A'], reasoning='dialog: advance')
    st = tools['get_game_state']()
    result['pos'] = st.get('player_position')
    result['location'] = st.get('location')
    result['ok'] = (i >= len(path))
except Exception as e:
    result['err'] = repr(e)
