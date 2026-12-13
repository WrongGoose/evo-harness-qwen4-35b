"""dump_map_rows

Safely prints a labeled window of the map grid (rows with y-index, columns with x-tens/ones ruler) so the agent can read terrain without hand-counting strings. Fixes the recurring run_code crashes ('list index out of range', 'object of type int has no len') caused by unguarded grid indexing.

effectiveness: high
"""
