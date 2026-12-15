# Continual Harness, Qwen4-35B-A3B

A language model playing Pokémon Red with [Continual Harness](https://github.com/sethkarten/continual-harness): it starts with almost nothing and writes its own policy, skills, sub-agents and memories as it plays. This repository is what it has written so far. A commit is made each time the harness finishes an evolution pass or the player reaches a milestone, so the history here is the history of the harness.

Model: `qwen4-35b-a3b`

| | |
|---|---|
| `policy.md` | the policy the player is following now, as it last rewrote it |
| `skills/` | code it wrote to do things in the game (27) |
| `subagents/` | helpers it defined for itself (117) |
| `memory/` | what it decided was worth remembering (132) |
| `milestones.md` | how far it has got (15 reached) |
| `evolution_log.jsonl` | one line per evolution pass: what was created, changed or retired |

Everything here was written by the model. Nothing is edited by hand.
