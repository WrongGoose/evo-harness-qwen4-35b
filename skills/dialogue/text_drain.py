"""text_drain (A-until-overworld with stall detection)

Drains dialogue/battle text by pressing A until the context returns to overworld or the text stalls 3 identical reads. Use for ANY multi-screen dialogue, post-battle text chains, and NPC scripts. Returns stalled=true if a genuine lock is detected (then escalate per the ladder, do not retry).

effectiveness: high
"""
last = None; same = 0; n = 0
ctx = None
maxp = args.get('max', 20)
want = args.get('want_context', 'overworld')
while n < maxp:
    st = tools['get_game_state']()
    txt = st['state_text'][-200:]
    ctx = st.get('context', '')
    if ctx and ctx.lower() != 'dialog' and ctx.lower() != 'battle' and ctx.lower() != want:
        pass
    if ctx and want and want.lower() in ctx.lower():
        break
    if txt == last:
        same += 1
        if same >= 3:
            break
    else:
        same = 0
        last = txt
    tools['press_buttons'](buttons=['A'], reasoning=f'text_drain press {n}')
    n += 1
result = {'presses': n, 'context': ctx, 'stalled': same >= 3, 'tail': last}
