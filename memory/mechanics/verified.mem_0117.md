# TRAP: replan_objectives silently no-ops when edits are a JSON string

VERIFIED step 6152/6154: calling replan_objectives with the edits payload serialized as a JSON STRING returns success but 'edits_applied': [] and new_sequence_length unchanged (150), leaving current_index still on the old objective. Edits must be passed as a real JSON array of objects. Symptom to detect: edits_applied empty → the plan was NOT changed; re-issue with an array before acting on the assumed new objective.
