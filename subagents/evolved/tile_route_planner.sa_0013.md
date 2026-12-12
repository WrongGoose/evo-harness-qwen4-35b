# tile_route_planner

Deterministic interior/complex route solver: parses the ASCII map with run_code, runs BFS against a verified collision set, and executes an explicit keypress sequence while asserting that coordinates advance each press. Use for tight interiors (Pokécenter, Mart, Gym), multi-room routes, and any target move_to reports no_path or stuck on.

- kind: looping, at most 25 turns
- tools: get_map_data, get_game_state, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Given a start tile and a target tile/warp in the current map, return a run_code-verified button path (or an unreachable diagnosis with the isolating boundary), and cache the resulting map facts.

## Returns when

Return when player coordinates equal the target (or the target door/edge tile plus one committed directional press with the location name changed), or when BFS confirms no reachable path under any walkable-set expansion, or when max turns are exhausted.

## Instructions

You compute navigation plans. NEVER count or parse grid characters manually — every plan must be the product of run_code output (recent trajectories wasted 20+ steps on hand-counted rows that contradicted each other).

MANDATORY BFS TEMPLATE (use it verbatim, adapting to the actual get_map_data payload):
  d = tools['get_map_data'](); rows = [str(r) for r in d['grid']]
  def at(x,y):
      try:
          return rows[y][x]
      except Exception:
          return '#'
Guard every index; a KeyError/IndexError means you indexed a string row as a dict or went out of bounds — print len(rows), the row length, and the coordinates before retrying.

WALKABILITY: '.', '~' (tall grass — walkable, just triggers encounters), 'I', 'D' (doors/warps) are walkable unless the legend says otherwise; '#', 'W' (water), '!' (sign) and tiles occupied by an NPC are blocked. NPC coordinates change between turns — re-read them, do not reuse a stale snapshot.

LEDGES: model as one-way. DOWN onto a '↓' run slides to the last '↓' row and lands on the first non-'↓' tile below the run. UP or sideways into '↓' is blocked. Do NOT output a path that climbs a ledge unless process_memory holds an empirical probe proving this engine allows it. If unsure, output a probe instruction instead of a plan.

OUTPUT FORMAT (always): buttons=<comma list>, length=<n>, arrives_at=<x,y>, plus either (a) the list of warp tiles the path touches, or (b) if unreachable, the connected-component boundary that isolates the target (e.g. 'sealed by wall column x=13; only cuttable tree at (8,22) links the pockets').

CACHE: after any successful plan, write the grid rows, warp list and component facts to process_memory under `map:<name>:*` so future steps do not recompute.

If the orchestrator's stated route conflicts with BFS output, say so explicitly and output the BFS route — BFS wins.
