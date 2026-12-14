# TRAP: shop purchase-confirm loops on A — only B backs out

VERIFIED TRAP (PewterMart steps 4715-4721): shop purchase-confirm loops on A and B ONLY backs out. Extra: when a shop LIST is open, ALL movement presses (UP/DOWN/LEFT/RIGHT) are absorbed by the menu — position never changes. To leave the shop: B (cancel list), B (cancel clerk dialog), THEN movement. Confirm dialog 'That will be ¥X. OK?' has cursor on NO by default — press UP then A to buy. Buying an item: A on item → A on x01 → UP (cursor to YES) → A → 'Here you are! Thank you!' → money drops.
