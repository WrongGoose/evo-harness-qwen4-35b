"""battle_sweep

One-step battle resolver: loops until overworld, picks FIGHT and uses EMBER (cursor DOWN x2), drains all battle text with A. Use via run_skill for EVERY wild battle instead of hand-driving.

effectiveness: high
"""
result = {'ok': False, 'phase': 'start', 'steps': 0}
try:
    for _ in range(40):
        st  = tools['get_game_state']()
        txt = (st.get('state_text') or '')
        low = txt.lower()
        if 'context: overworld' in low and 'fainted' not in low[-160:]:
            result = {'ok': True, 'phase': 'overworld'}; break
        if 'fight' in low and 'item' in low and 'run' in low:
            tools['press_buttons'](buttons=['A'], reasoning='battle_sweep: FIGHT')
            result['steps'] += 1
            for _ in range(2):
                tools['press_buttons'](buttons=['DOWN'], reasoning='battle_sweep: cursor DOWN')
                result['steps'] += 1
            tools['press_buttons'](buttons=['A'], reasoning='battle_sweep: attack')
            result['steps'] += 1
        else:
            tools['press_buttons'](buttons=['A'], reasoning='battle_sweep: advance text')
            result['steps'] += 1
except Exception as e:
    result = {'ok': False, 'error': str(e)}
