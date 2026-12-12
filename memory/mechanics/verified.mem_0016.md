# TRAP: process_skill entries are not runnable via run_skill

VERIFIED (steps 155, 190): process_skill add/update (e.g. 'battle_turn', 'clear_dialogue') returns success:true, but run_skill with that skill_id fails with 'Skill not found'. Only built-in skills (move_to, get_game_state, replan_objectives, process_memory) are executable. Do NOT plan a step around running a self-authored skill — fall back to manual batching: battle = A×12 loops until context leaves 'battle'; dialogue = A×2-3 until context returns to 'overworld'. Confirmed twice, treat as permanent.
