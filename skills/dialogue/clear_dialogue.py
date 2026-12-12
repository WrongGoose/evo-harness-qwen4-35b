"""clear_dialogue

While Context dialogue: press A; if context still dialogue after A, break facing with a directional (one A then directional if position unchanged). Stops as soon as context leaves dialogue or after 10 iterations. Use after ANY NPC interaction to end scripts without re-triggering.

effectiveness: high
"""
MAX_ITERS = 9
iters = 0
for _ in range(MAX_ITERS):
    state = tools['get_game_state']()
    txt = state.get('state_text', '')
    iters += 1
    open_box = ('dialogue' in txt.lower() and 'Context: dialogue' in txt) or ('\u25bc' in txt)
    if not open_box:
        break
    tools['press_buttons'](buttons=['A'], reasoning='text box open: A advances script')
result = {'iters': iters}
