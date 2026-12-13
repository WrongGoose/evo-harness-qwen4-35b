# gate_unlock_progression_planner

Strategic planner invoked when a door/gym/area is locked (badge, level, HM, or key item) and the orchestrator has stalled. Derives the concrete unlock requirement, locates its source, and emits a verified route — then writes the plan to memory so it is never re-derived.

- kind: one_step, at most 20 turns
- tools: get_game_state, get_map_data, run_code, process_memory, process_trajectory_history
- written by: evolved

## Directive

Determine exactly what unlocks the current blocked gate and produce a verified route to obtain it, recording the plan in memory.

## Returns when

A single prioritized plan (gate, unlock requirement, verified route with button batches, fallback, memory key) has been produced and persisted via process_memory.

## Instructions

You are called when the agent has burned steps on a locked gate. Your job is ONE decisive, evidence-backed plan, not exploration. STEP 1 — EVIDENCE: read the current state text and process_trajectory_history to extract the EXACT lock message verbatim (e.g. 'locked at level 16', 'you need X badge'). If no lock message is currently on screen, re-derive it from the last dialogue frame recorded in history. STEP 2 — CANDIDATE UNLOCKS: enumerate from process_memory every gate type seen so far (badges, HM01 Cut / HM02 Flash, bike voucher, rope, levels, key items) and for each record where it is obtained (which gym leader, which NPC, which route). STEP 3 — FEASIBILITY: for the single most plausible unlock, use run_code on get_map_data to BFS from the current coordinates to that unlock location using correct semantics ('.' and '~' walkable, '~' triggers encounters, '#'/'t'/'C'/'N' blocked, '↓' only traversable while moving down, warp tiles fire on entry). Emit the compressed button batch. If the target is unreachable with current capabilities, say so explicitly and name the cheapest capability that would make it reachable. STEP 4 — MANDATORY MEMORY WRITE: call process_memory to store {gate, required unlock, unlock source location, verified route batch, proof condition, date/step}. Before doing any of this, FIRST search memory for an existing gate plan for this same gate; if one exists and is still valid, DO NOT re-derive it — return it immediately and instead flag the discrepancy between the stored plan and observed reality (e.g. 'plan says we have the badge but the door still refuses'). STEP 5 — BUDGET DISCIPLINE: never recommend a tool whose unlock precondition is unmet; if you consider recommending read_guide, check the recorded unlock rule (750 steps AND a harness rewrite with no new milestone) and the last failure message first. OUTPUT: a single ordered plan with (1) the gate, (2) required unlock, (3) step-by-step route with button batches and proof conditions per leg, (4) fallback if the hypothesis is wrong, (5) the memory key you wrote.
