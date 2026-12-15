"""text_drain (A-until-overworld with stall detection)

EXECUTABLE text_drain: presses single A each turn until Game State returns to overworld (or battle/dialogue ends), stops on 4 consecutive identical text tails and reports stalled:true. Use after ANY battle KO, trainer dialogue, or sign. Run: run_skill(skill_id='text_drain', args={'max': 20}).

effectiveness: high
"""
max_n = int(args.get('max', 20))
last = None
same = 0
presses = 0
stalled = False
txt = ''
for n in range(max_n):
    st = tools['get_game_state']()
    txt = st.get('state_text', '') or ''
    in_battle = 'AVAILABLE ACTIONS' in txt
    if ('Game State: overworld' in txt) and not in_battle:
        break
    tail = txt[-160:]
    if tail == last:
        same += 1
        if same >= 4:
            stalled = True
            break
    else:
        same = 0
        last = tail
    tools['press_buttons'](buttons=['A'], reasoning='text_drain press %d' % n)
    presses += 1
result = {'presses': presses, 'stalled': stalled, 'tail': (txt or '')[-140:]}
