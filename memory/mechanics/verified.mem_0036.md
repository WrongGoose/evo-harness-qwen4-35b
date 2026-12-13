# Scripted (post-event) dialogue is not cancellable by direction keys

During Blue's post-battle script on Route22 at (29,4), a LEFT press produced no movement and did not close the dialogue — direction presses are fully ignored while Context=dialogue, even when the adjacent tile looks open. The only way out is A-pressing until the script ends. (This refines mem_0024: 'break NPC proximity sideways' works for accidental re-triggered NPC talk, but NOT for scripted/locked dialogue.)
