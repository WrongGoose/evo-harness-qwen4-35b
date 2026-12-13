"""wait_and_watch

Bounded time-wander test: loops a small movement pattern inside the current map while snapshotting the objects list, breaking as soon as any object changes (e.g. GAMBLER_ASLEEP wakes to GAMBLER). Use to test time/step-based NPC events without burning 50+ turns.

effectiveness: high
"""
target = args.get('target', 'GAMBLER')
max_iters = args.get('iters', 40)
pattern = args.get('pattern', ['DOWN','RIGHT','UP','LEFT'])
changes = []
seen_objs = None
for i in range(max_iters):
    data = tools['get_map_data']()
    objs = sorted([(o['sprite_name'], o['x'], o['y']) for o in data.get('objects', [])])
    if seen_objs is None:
        seen_objs = objs
    if objs != seen_objs:
        changes.append({'iter': i, 'objs': objs})
        break
    if ('ASLEEP' not in ' '.join(o[0] for o in objs)) and any(target in o[0] for o in objs):
        changes.append({'iter': i, 'status': 'TARGET AWAKE', 'objs': objs})
        break
    for btn in pattern:
        tools['press_buttons'](buttons=[btn], reasoning='wander iter %d btn %s to pass game time' % (i, btn))
final = tools['get_map_data']()
result = {'changed': bool(changes), 'changes': changes[:5], 'final_pos': final.get('player'), 'final_objs': sorted([o['sprite_name'] for o in final.get('objects', [])])}
