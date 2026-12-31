---
type: mechanic
system: Level
order: 6
status: draft
owner: Weema
links:
  - modifies: Move limit
  - modifies: Win bonus
---

## Purpose
Gives the levels a rhythm, with peaks the player can see coming.

## Rules
1. Each level is tagged normal, hard or very hard.
2. The tag guides how many moves the [[Move limit]] gives.
3. Harder levels pay more coins in the [[Win bonus]].

| Tag | Target win rate | Coin multiplier |
|---|---|---|
| Normal | 60% | 1 |
| Hard | 30% | 2 |
| Very hard | 15% | 3 |

## Tuning values
| Value | Placeholder |
|---|---|
| Hard level every | 5 levels |

## Edge cases
- Two very hard levels never follow each other.
