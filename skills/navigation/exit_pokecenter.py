"""exit_pokecenter (loop-out)

Escape ViridianPokecenter: cycles movement/A button variants one at a time, re-reading location after every press, and stops the instant the map changes. Use when standing on an exit warp tile that won't fire.

effectiveness: medium
"""
seq = args.get('seq', ['DOWN','LEFT','DOWN','RIGHT','UP','DOWN','A','LEFT','RIGHT','UP','DOWN','A'])
max_tries = args.get('max_tries', len(seq))
exited = False
last = None
for i in range(max_tries):
    st = tools['get_game_state']()
    last = st.get('location') if isinstance(st, dict) else str(st)[:80]
    if last and 'Pokecenter' not in str(last):
        exited = True
        break
    btn = seq[i % len(seq)]
    tools['press_buttons'](buttons=[btn], reasoning='exit pokecenter attempt %d: %s' % (i, btn))
result = {'exited': exited, 'tries': i+1, 'last_location': last}
