"""battle_finish (executable)

EXECUTABLE full-battle closer: from anywhere in a live battle (wild or trainer), presses single A until the battle ends (overworld returns). A-loop handles: intro text, FIGHT menu, move list (SCRATCH commits), attack text, KO, EXP, prize money, post-battle dialogue — one press per transition per mem_0061. Args: max (default 45), hp_floor (default 20; returns early with note if Charmeleon drops below it). Run: run_skill(skill_id='battle_finish', args={'max':45,'hp_floor':20}). Reports presses/stalled/note/tail.

effectiveness: high
"""
import re
max_n = int(args.get('max', 45))
hp_floor = int(args.get('hp_floor', 20))
presses = 0
stalled = False
last = None
same = 0
note = ''
txt = ''
for n in range(max_n):
    st = tools['get_game_state']()
    txt = st.get('state_text', '') or ''
    in_battle = 'AVAILABLE ACTIONS' in txt
    if ('Game State: overworld' in txt) and not in_battle:
        break
    mm = re.search(r'Charmeleon \(Lv\.(\d+)\) HP: (\d+)', txt)
    if mm:
        if int(mm.group(2)) < hp_floor:
            note = 'HP FLOOR: %s HP, Lv%s' % (mm.group(2), mm.group(1))
            break
        if mm.group(1) != '29':
            note = 'LEVEL UP: now Lv%s' % mm.group(1)
    if in_battle:
        tail = txt[-160:]
        if tail == last:
            same += 1
            if same >= 5:
                stalled = True
                break
        else:
            same = 0
            last = tail
    tools['press_buttons'](buttons=['A'], reasoning='battle_finish press %d' % n)
    presses += 1
result = {'presses': presses, 'stalled': stalled, 'note': note, 'tail': (txt or '')[-140:]}
