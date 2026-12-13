# open_question: run_skill clear_dialogue not found despite update success

open_question: step 176 process_skill(update, id=clear_dialogue, code=...) returned success:true, but step 190 run_skill(skill_id='clear_dialogue') returned 'Skill not found'. Hypothesis: run_skill only finds entries with an auto-assigned skill_XXXX id, or the code field didn't persist on update. Do NOT retry identical run_skill call. Manual fallback: A-batch while 'Context: dialogue' or ▼ present (works reliably). Test with run_skill once more only in overworld after verifying entry via process_skill read.
