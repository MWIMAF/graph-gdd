---
type: mechanic
system: Boosters
order: 5
status: draft
owner: Weema
links:
  - consumes: Booster inventory
  - creates: Special tile
---

## Purpose
Lets the player prepare for a hard level.

## Rules
1. Before a level, the player can pick boosters from the [[Booster inventory]].
2. Each one puts a [[Special tile]] on the board at the start.
3. They are taken from the inventory when the first move is made.

## Tuning values
| Value | Placeholder |
|---|---|
| Most picked at once | 3 |
| Unlocked at level | 8 |

## Edge cases
- They never land next to each other, so no free combo is given.
- If the player quits before the first move, they are kept.
