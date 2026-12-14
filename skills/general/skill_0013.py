"""exhausted_region_abort_ledger

Guidance skill for a region whose content is provably exhausted. Before opening any movement objective: (1) price it in steps with a literal metric (a location-string change or a party/dex change) and a named abort threshold; (2) if a pure grid analysis of the dumped map already proves the target unreachable, close the objective for FREE with a negative memory write instead of walking it; (3) when the metric does not move by the threshold, write one 'ABORTED: <id> — <evidence>' entry to status/progression and close immediately, never extending the budget; (4) keep at most one authoritative 'run_ledger_*' entry that supersedes older snapshots so future windows do not re-pay probe costs; (5) never start an objective whose only premise is a source (guide/sign/memory) already inventoried verbatim.

effectiveness: high
"""
