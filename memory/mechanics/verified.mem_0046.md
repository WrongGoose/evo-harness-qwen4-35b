# TRAP: run_skill fails for battle_sweep / battle_turn / smart_nav — manual battle driving only

TRAP: run_skill only accepts a small set of runnable skills. Agent-authored process_skill entries all return 'Skill X not found' — battle_sweep, battle_turn, smart_nav, nav_bfs_exec, plus re-confirmed at step 6655 (text_drain) and step 6699 (battle_finish). Never spend a step probing a new skill_id; drive battles and dialogue manually (single press per menu transition + bounded A-drain batches).
