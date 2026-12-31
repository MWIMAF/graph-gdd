---
type: mechanic
system: Board
order: 5
status: draft
owner: Weema
---

## Purpose
Decides which colours enter the board, so each level can have its own feel.

## Rules
1. Each level lists its colours and a weight for each one.
2. A new tile picks a random colour using those weights.
3. The first board is made with the same weights and must not contain a match.

## Tuning values
| Value | Placeholder |
|---|---|
| Colours per level | 4 to 6 |
| Default weight | 1 |

## Edge cases
- A weight of 0 means the colour is on the first board but never falls in.
- The same level and random seed must always give the same tiles, so bugs can be replayed.
