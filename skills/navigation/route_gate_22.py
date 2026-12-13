"""route_gate_22

Scripted fixed-route walk from Route22 (16,4) to the door warp at (8,5)→ROUTE_22_GATE. Executes the exact 41-press sequence, clears any battle/dialog that interrupts (A-batches), and stops if the location changes (warp succeeded). Use with args={} when standing at (16,4) on Route22.

effectiveness: high
"""
seq = ['DOWN']*8 + ['LEFT']*14 + ['UP']*2 + ['RIGHT']*9 + ['UP']*2 + ['LEFT']*3 + ['UP']*3
done = 0
st = tools['get_game_state']()
for btn in seq:
    txt = st.get('state_text', '') or ''
    loc = st.get('location', '') or ''
    if loc and loc != 'Route22':
        break
    low = txt.lower()
    if 'battle' in low or '\u25bc' in txt or 'dialogue' in low:
        tools['press_buttons'](buttons=['A']*12, reasoning='clearing battle/dialog before continuing fixed route')
        st = tools['get_game_state']()
        txt2 = st.get('state_text', '') or ''
        if '\u25bc' in txt2:
            tools['press_buttons'](buttons=['A']*6, reasoning='second clear pass on lingering dialog')
            st = tools['get_game_state']()
    tools['press_buttons'](buttons=[btn], reasoning='route_gate_22 step %d: %s' % (done, btn))
    done += 1
    st = tools['get_game_state']()
result = {'pressed': done, 'final_location': st.get('location') if st else None}
