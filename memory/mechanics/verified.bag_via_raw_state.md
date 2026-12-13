# VERIFIED: bag contents readable via raw_state.game.items (no menus needed)

Step 968: get_game_state()['raw_state']['game'] exposes 'money' (3175) and 'items' ([{item_id, name, quantity}]) — currently ONLY OAK's PARCEL x1. No COFFEE owned. Also raw_state['map']['tiles'] and raw_state['player']['party'] available. Use run_code on raw_state instead of opening START menus to check inventory/party.
