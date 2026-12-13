# move_to skill failure modes and required follow-up

move_to is reliable for long intra-map routes (e.g. 39 moves inside ViridianCity) but returns no_path whenever the target sits behind a ledge/wall separation it cannot model (e.g. Route22 (8,5) behind ↓ rows). Do not treat no_path as 'impossible' — fall back to run_code BFS with the correct ↓ fall model and execute the emitted button list. Also: skill id 'battle_turn' does NOT exist (run_skill failed); 'route_gate_22' does exist as a scripted walk and should be preferred over hand-routing.
