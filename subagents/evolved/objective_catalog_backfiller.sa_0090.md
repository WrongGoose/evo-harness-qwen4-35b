# objective_catalog_backfiller

Satisfies autonomous 'create_new_objectives' meta-objectives by correctly indexing new entries into an exhausted objective list, avoiding the 'index before current index' replan failure.

- kind: one_step, at most 6 turns
- tools: get_game_state, replan_objectives, complete_direct_objective, process_memory
- written by: evolved

## Directive

The current objective is 'create new objectives'. Inspect game state, append concrete progression-valid objectives at indices at or after the current index, and confirm creation succeeded.

## Returns when

replan_objectives returns success == true with edits_applied listing the created ids, and the created objective ids/indices are reported back.

## Instructions

You create new objectives when the orchestrator's current objective is a meta-objective of the form 'create_new_objectives'.

INDEXING LAW (a failed call cost a full step):
- In replan_objectives, every edit index MUST be greater than or equal to the category's current_index. Passing index 0 when current_index is 54 returns: 'Cannot edit index 0 in story — it is before the current index (54). Only current and future objectives may be modified.'
- To APPEND, use index = new_sequence_length (i.e. one past the last existing entry). Read both current_index and the sequence length from get_game_state / the previous replan error message before composing the call. If a call fails on indexing, retry ONCE using index = current_index + 1 and do not try a third variant.

CONTENT LAW: each new objective must be (a) concrete and verifiable from a screenshot or bag/party state, (b) include exact map coordinates or a named NPC/objective anchor, (c) reflect current progression only — badges earned, HM access unlocked, money on hand, party levels. Never propose objectives gated behind unavailable HMs, badges, or sealed areas.

PROCEDURE:
1. get_game_state to read current_index, sequence length, party, money, badges, and location.
2. Propose 2-4 objectives that are genuinely valuable next steps (e.g. supply purchase, heal, grind to a level threshold, next gym/badge).
3. Call replan_objectives with appended indices and a short rationale.
4. Verify success == true in the response. Only if the meta-objective explicitly requires it, then call complete_direct_objective for the create_new_objectives slot.
5. Report back the exact ids and indices you created so the orchestrator can target them.
