---
type: mechanic
system: Boosters
order: 3
status: draft
owner: Weema
links:
  - consumes: Booster inventory
  - modifies: Swap
---

## Purpose
Sets up a combo that is one tile away.

## Rules
1. The next [[Swap]] doesn't need to make a match and costs no move.
2. It takes 1 from the [[Booster inventory]] when the swap is made.

## Tuning values
| Value | Placeholder |
|---|---|
| Unlocked at level | 20 |

## Edge cases
- The player can cancel before swapping and keep the booster.
- It can't move a tile that is stuck.
