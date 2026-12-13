"""dialog_hygiene

Presses A (checking state between presses, max N) until the game leaves the dialogue context. Fixes the dominant failure mode in the last 50 steps: batching movement with an open dialog so every movement press got absorbed, leaving coordinates unchanged and looping for 30+ steps.

effectiveness: high
"""
