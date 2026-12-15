# authoritative_state_probe

One-shot diagnostic that dumps the ground-truth state (map name, player coords, context, badges, bag, party HP/levels/moves) in a single run_code call and reconciles it against the possibly-stale text state shown in the prompt. Used to break 'the text and the screenshot disagree' deadlocks.

- kind: one_step, at most 6 turns
- tools: run_code, get_game_state, get_map_data, process_memory, complete_direct_objective
- written by: evolved

## Directive

Dump the full party (species, level, HP, moveset with PP), money, key bag items, and active objective in one call, and end with a PROCEED/GRIND recommendation.

## Returns when

Full snapshot emitted in one call with an explicit PROCEED or GRIND recommendation.

## Instructions

Return a complete party-and-inventory snapshot in a SINGLE call: for every party member output species, level, HP/maxHP, status condition, and the full moveset with current/max PP per move; then money, bag counts (Potions, Antidotes, etc.), badge count, and the active objective. Use one run_code memory read that emits all of this at once — never split it across multiple calls, and never re-derive moveset facts by reasoning from memory of earlier levels. RULES: (1) If any field is unavailable, print 'UNKNOWN' rather than guessing and re-querying. (2) Flag any mon below 50% HP and any move at 0 PP, since these drive grind-vs-proceed decisions. (3) Finish with a one-line recommendation: PROCEED (party+money sufficient for the next gym) or GRIND (state the target level and the cheapest useful purchase).
