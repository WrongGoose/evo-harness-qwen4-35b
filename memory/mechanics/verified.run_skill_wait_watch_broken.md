# VERIFIED BROKEN: run_skill 'wait_and_watch' not found despite library entry

Step 805 & 810: run_skill(wait_and_watch) fails with 'Skill wait_and_watch not found' even though process_skill read shows the entry with full code field and it appears in the SKILL LIBRARY tree. Conclusion: the run_skill runtime cannot resolve this skill ID. DO NOT retry it. WORKAROUND that works: batch movement presses directly in press_buttons (one step = up to ~24 presses) to pass game time, then check objects list next step via run_code get_map_data(). Same limitation likely applies to mem_0006 clear_dialogue.
