# VERIFIED-NEGATIVE: run_skill bfs_pilot errors 'Skill not found' at step 4459

VERIFIED step 4459: run_skill(skill_id='bfs_pilot') returned {'success': false, 'error': 'Skill bfs_pilot not found'} even though the skill library tree lists it. Do NOT call bfs_pilot again. Blacklist joins smart_nav, move_to2, battle_turn. Working fallback: run_code BFS on tools['get_map_data']()['grid'] to compute a ledge-aware button string, then execute via press_buttons batch. Also mem_0016: process_skill entries are not runnable — only skills with code executed via run_skill.
