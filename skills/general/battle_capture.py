"""battle_capture (wild catch)

Executable wild-battle Poké Ball capture loop. State-driven: one heuristic action per iteration, re-reads game state each loop. Uses verified facts: cursor starts on FIGHT, POKÉ BALL is the 6th bag slot (DOWN×5), post-catch nickname prompt defaults YES and DOWN selects NO, single A opens menu, batches desync so act one at a time. Best-effort heuristics — if state text does not match a known pattern it presses A once and re-observes.

effectiveness: medium
"""
import re

max_iters = args.get('max_iters', 40)
log = []
battle_started = False
catch_attempted = False

state = tools['get_game_state']()
st = state.get('state_text', '')

def up(st):
    return st.upper()

for i in range(max_iters):
    state = tools['get_game_state']()
    st = state.get('state_text', '')
    u = up(st)
    log.append({'i': i, 'loc': state.get('location'), 'snip': st[:160].replace(chr(10), ' | ')})

    in_battle = ('VS' in u) or ('FIGHT' in u and 'BAG' in u and 'RUN' in u) or ('APPEARED' in u and 'WILD' in u)
    if in_battle:
        battle_started = True
    elif battle_started:
        break  # battle ended (caught / fled / fainted), we are back out

    if 'CAUGHT' in u or 'NICKNAME' in u or 'DEX DATA' in u:
        tools['press_buttons'](buttons=['A'], reasoning='ANALYZE: post-catch prompt (nickname/dex) visible. PLAN: press A to accept default and close; expect overworld or battle end.')
        continue

    if 'FIGHT' in u and 'BAG' in u and 'RUN' in u:
        if not catch_attempted:
            tools['press_buttons'](buttons=['RIGHT'], reasoning='ANALYZE: battle menu, cursor on FIGHT. PLAN: RIGHT to BAG (slot order FIGHT/BAG/PKMON/RUN), expect cursor on BAG.')
        else:
            tools['press_buttons'](buttons=['A'], reasoning='ANALYZE: battle already attempted with ball; re-open menu to try again or observe. PLAN: A.')
        continue

    if 'BAG' in u and ('POKE BALL' in u or 'BALL' in u or 'ITEM' in u):
        if not catch_attempted:
            catch_attempted = True
            for d in range(5):
                tools['press_buttons'](buttons=['DOWN'], reasoning='ANALYZE: bag item list open; POKÉ BALL is slot 6 per mem_0101. PLAN: DOWN one step toward slot 6.')
            tools['press_buttons'](buttons=['A'], reasoning='ANALYZE: cursor should now be on POKÉ BALL (slot 6). PLAN: A to throw the ball at the wild Pokémon; expect catch animation or break-out.')
        else:
            tools['press_buttons'](buttons=['A'], reasoning='ANALYZE: bag open again after break-out; try ball once more or back out. PLAN: A.')
        continue

    # unknown state (text animations, enemy attack, etc.)
    tools['press_buttons'](buttons=['A'], reasoning='ANALYZE: unknown battle sub-state; text still advancing. PLAN: single A to advance one page, then re-observe.')

result = {'battle_started': battle_started, 'catch_attempted': catch_attempted, 'iters': len(log), 'log_tail': log[-6:]}
