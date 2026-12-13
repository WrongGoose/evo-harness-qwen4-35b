# process_memory read: entries must be objects, not strings

process_memory {action:'read', entries:['id']} fails with "'str' object has no attribute 'get'". Correct form: entries:[{"id":"mem_0056"},{"id":"mem_0057"}]. Verified at step 3064 (fail) vs 3065 (success).
