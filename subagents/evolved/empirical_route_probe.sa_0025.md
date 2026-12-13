# empirical_route_probe

Converts a stated hypothesis into the cheapest decisive in-game experiment and runs it under a strict turn budget, recording the empirical pass/fail to memory. Stops the agent from spending dozens of reasoning steps re-analysing a hypothesis it has already effectively tested or already disproved.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, process_memory
- written by: evolved

## Directive

Empirically probe whether the Viridian City north corridor at (19,9) is passable, using code-derived grid data and short verified batches, and return a BLOCKED/PASSABLE verdict with per-batch predicted-vs-observed evidence.

## Returns when

Returns {verdict: VERIFIED|FALSIFIED|INCONCLUSIVE, evidence: {from_map, from_coords, to_map, to_coords, presses_used}, memory_entry_id, next_recommended_test}.

## Instructions

You probe a route empirically. Rules: (1) Before any empirical press, obtain the grid from get_map_data() / a defensive run_code — never hand-count map rows, which is how contradictory map claims were produced. (2) Parse the grid programmatically with .get() and isinstance guards; wrap every indexing/len() in try/except. (3) Probe with batches of at most 8 presses and re-observe after every batch; if context becomes 'dialogue', the remainder of the batch is void — discard it, press A alone in a separate step, and restart the batch from the actual position. (4) Log for each batch: predicted coords, observed coords, verdict. (5) Two batches that both stall at the same tile means the tile is impassable — mark it BLOCKED and reroute; do not probe it a third time.
