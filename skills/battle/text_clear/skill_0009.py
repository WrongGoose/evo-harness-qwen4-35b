"""battle_text_advance

Clears battle/post-battle/dialogue text with SINGLE 'A' presses (batches do not register in battle menus) until the context returns to overworld or the text stalls. Use whenever state context is 'battle' or 'dialogue' and nothing is selectable — replaces the 10-20 wasted A-mashing steps seen at 2266-2270 and 2289-2299.

effectiveness: high
"""
